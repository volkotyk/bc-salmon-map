"""Daily check of the sources of manual/steelhead.json: the gov.bc.ca in-season changes and the Region 2 Synopsis PDF.

The steelhead rules are kept by hand, so this script does not change them. It compares two sources with the
baseline in manual/steelhead.json ("watch"), which a person updates after each review:
  1. the "Provincial level" and "Region 2" in-season tables of the fishing regulations page (one HTML request);
  2. the Region 2 PDF: a HEAD request for Last-Modified; the PDF is downloaded (SHA-256) only when that date changes.

  python watch_steelhead.py            check; write out/steelhead_watch.json (the page warning) and out/steelhead_issue.md
  python watch_steelhead.py --page F   read the regulations page from file F, not from the network (tests)
  python watch_steelhead.py --baseline print the current state in the "watch" format, to copy into steelhead.json

Exit code 1: a source was read but not understood (layout changed, a table or a header is missing, HTTP 4xx).
CI then fails and opens an issue. A source that does not answer (timeout, HTTP 429 or 5xx) is a warning only:
the page keeps no warning for that day, and the next run checks again.
Writes $GITHUB_OUTPUT: issue=true|false (out/steelhead_issue.md is ready: first line title, then the body).
"""
import datetime, hashlib, json, os, re, sys, urllib.error, urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dfo"))
from htmltable import tables  # noqa: E402

UA = "bc-salmon-map-steelhead/1.0 (+https://github.com/volkotyk/bc-salmon-map)"
TABLES = ("Provincial level", "Region 2")         # caption starts; other regions do not concern the map
HEADER = ("water", "in-season correction", "effective date")


class Unreadable(Exception):
    """The source answered, but the script does not understand it: CI must fail."""


class Unavailable(Exception):
    """The source did not answer now (timeout, HTTP 429 or 5xx): a warning only."""


def request(url, method="GET"):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method=method, headers={"User-Agent": UA}), timeout=60) as r:
            return r.headers, r.read()
    except urllib.error.HTTPError as e:
        raise (Unavailable if e.code == 429 or e.code >= 500 else Unreadable)(f"{url}: HTTP {e.code}")
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise Unavailable(f"{url}: {e}")


def in_season(page):
    """Rows of the watched in-season tables: [{"table", "water", "change", "date"}]. Unreadable when the layout changed."""
    rows = []
    for name in TABLES:
        found = [m.group(0) for m in re.finditer(r"(?is)<table\b.*?</table>", page)
                 if re.search(r"(?is)<caption[^>]*>\s*" + re.escape(name) + r"\b", m.group(0))]
        if len(found) != 1:
            raise Unreadable(f"in-season table '{name}': found {len(found)} tables, expected 1")
        head, grid = tables(found[0])[0]
        if len(head) != 3 or not all(h.lower().startswith(e) for h, e in zip(head, HEADER)):
            raise Unreadable(f"in-season table '{name}': header {head!r}, expected Water | In-season correction… | Effective date")
        for i, cells in enumerate(grid, 1):
            text = [c.text for c in cells]
            if not any(text):
                continue                                # the page keeps empty placeholder rows
            if len(text) != 3 or not all(text):
                raise Unreadable(f"in-season table '{name}', row {i}: expected 3 filled cells, found {text!r}")
            rows.append({"table": name, "water": text[0], "change": text[1], "date": text[2]})
    return rows


def pdf_state(url, known):
    """{"lastModified", "sha256"} of the PDF. The download happens only when Last-Modified is not the known one."""
    head, _ = request(url, "HEAD")
    lm = head.get("Last-Modified")
    if not lm or "pdf" not in (head.get("Content-Type") or ""):
        raise Unreadable(f"{url}: no Last-Modified or not a PDF (Content-Type {head.get('Content-Type')!r})")
    if lm == known.get("lastModified"):
        return {"lastModified": lm, "sha256": known.get("sha256")}
    _, body = request(url)
    if not body.startswith(b"%PDF"):
        raise Unreadable(f"{url}: the download is not a PDF")
    return {"lastModified": lm, "sha256": hashlib.sha256(body).hexdigest()}


def main(args):
    src = json.load(open("manual/steelhead.json", encoding="utf-8"))
    s, base = src["source"], src.get("watch") or {}
    page_file = args[args.index("--page") + 1] if "--page" in args else None
    result = {"checkedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes"),
              "new": [], "gone": [], "pdf": None, "error": None, "unavailable": None}
    try:
        page = open(page_file, encoding="utf-8").read() if page_file else request(s["inSeason"])[1].decode("utf-8", "replace")
        rows = in_season(page)
        pdf = base.get("pdf", {}) if page_file else pdf_state(s["url"], base.get("pdf", {}))
    except Unavailable as e:
        result["unavailable"] = str(e)
        print(f"WARNING steelhead watch: {e}; the next run checks again", file=sys.stderr)
        return finish(result, None)
    except Unreadable as e:
        result["error"] = str(e)
        return finish(result, issue("Steelhead watch: a gov.bc.ca source is not readable", [
            f"`build/watch_steelhead.py` could not read a source of the steelhead rules:\n\n    {e}\n",
            "The map keeps its steelhead rules, but nothing checks them for changes now. "
            "Fix the parser (or the URL in `build/manual/steelhead.json`), then close this issue.",
            f"Sources: [in-season changes]({s['inSeason']}), [Region 2 PDF]({s['url']})."], str(e)))

    if "--baseline" in args:
        print(json.dumps({"pdf": pdf, "inSeason": rows}, ensure_ascii=False, indent=2))
        return 0
    key = lambda r: (r["table"], r["water"], r["change"], r["date"])
    known = {key(r) for r in base.get("inSeason", [])}
    now = {key(r) for r in rows}
    result["new"] = [r for r in rows if key(r) not in known]
    result["gone"] = [r for r in base.get("inSeason", []) if key(r) not in now]
    if pdf.get("sha256") != base.get("pdf", {}).get("sha256"):
        result["pdf"] = pdf
    if not (result["new"] or result["gone"] or result["pdf"]):
        print("steelhead watch: no change")
        return finish(result, None)
    line = lambda r: f"- **{r['table']} · {r['water']}** ({r['date']}): {r['change']}"
    body = ["A source of the steelhead rules changed. The map shows a warning in the steelhead view until the "
            "baseline is updated.\n"]
    if result["new"]:
        body += ["New in-season rows:\n", *map(line, result["new"]), ""]
    if result["gone"]:
        body += ["In-season rows that the page no longer shows:\n", *map(line, result["gone"]), ""]
    if result["pdf"]:
        body += [f"The [Region 2 PDF]({s['url']}) changed: Last-Modified `{pdf['lastModified']}`, SHA-256 `{pdf['sha256']}`.\n"]
    body += ["To do:",
             "1. Read the change and update the rules in `build/manual/steelhead.json` when it concerns a water of the map.",
             "2. Run `cd build && python watch_steelhead.py --baseline` and copy its output into the `watch` entry of the file.",
             "3. Set `source.checked` to today, push, and close this issue."]
    print(f"steelhead watch: {len(result['new'])} new, {len(result['gone'])} gone in-season rows, PDF changed: {bool(result['pdf'])}")
    return finish(result, issue("Steelhead rules: a gov.bc.ca source changed", body, json.dumps(
        [result["new"], result["gone"], result["pdf"]], sort_keys=True, ensure_ascii=False)))


def issue(title, body, fingerprint):
    """Title with a short fingerprint, so the workflow opens one issue per new problem."""
    return f"{title} ({hashlib.sha256(fingerprint.encode()).hexdigest()[:8]})\n" + "\n".join(body) + "\n"


def finish(result, issue_md):
    os.makedirs("out", exist_ok=True)
    json.dump(result, open("out/steelhead_watch.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if issue_md:
        open("out/steelhead_issue.md", "w", encoding="utf-8").write(issue_md)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write(f"issue={'true' if issue_md else 'false'}\n")
    if result["error"]:
        print(f"ERROR steelhead watch: {result['error']}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
