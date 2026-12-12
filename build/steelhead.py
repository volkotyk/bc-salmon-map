"""Read manual/steelhead.json (hand-kept steelhead rules), check it against rules.json, and expand it for the page.

  python steelhead.py    check only: exit code 1 and the reasons when the file is wrong

assemble.py calls load(). The result: {"source": {...}, "waters": {id: {"rules": [...], "notes": [...]}}}, one entry
for every fresh water of rules.json. Each rule has sp "steelhead"; a rule for a part of the water keeps its "where" text.
A wrong file stops the build: a wrong rule on the map is worse than no page update.
"""
import datetime, json, re, sys

TYPES = {"retain", "release", "closed", "gear"}
MD = re.compile(r"(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$")
LANGS = ("uk", "en", "fr")


def load(path="manual/steelhead.json", rules_path="rules.json"):
    src = json.load(open(path, encoding="utf-8"))
    fresh = {w["id"] for w in json.load(open(rules_path, encoding="utf-8"))["waters"] if not w.get("tidal")}
    errors = []

    def text(v, at):
        if isinstance(v, str) and v.startswith("@"):
            name, v = v, src["texts"].get(v[1:])
            if v is None:
                errors.append(f"{at}: no text {name!r} in 'texts'")
                return None
        if not (isinstance(v, dict) and all(isinstance(v.get(k), str) and v[k].strip() for k in LANGS)):
            errors.append(f"{at}: a text needs non-empty uk, en and fr")
            return None
        return {k: v[k] for k in LANGS}

    def rule(r, at):
        if not (MD.match(r.get("from", "")) and MD.match(r.get("to", ""))):
            errors.append(f"{at}: from/to must be MM-DD")
        if r.get("type") not in TYPES:
            errors.append(f"{at}: type must be one of {sorted(TYPES)}")
        out = {"sp": "steelhead", "from": r.get("from"), "to": r.get("to"), "type": r.get("type"), "lim": text(r.get("lim"), at)}
        if "where" in r:
            out["where"] = text(r["where"], at + " where")
        return out

    unknown = set(src["waters"]) - fresh
    if unknown:
        errors.append(f"waters not in rules.json as fresh waters: {sorted(unknown)}")
    regional = rule(src["regional"], "regional")
    waters = {}
    for wid in sorted(fresh):
        e = src["waters"].get(wid, {})
        rules = ([regional] if e.get("regional", True) else []) + [rule(r, f"{wid} rule {i + 1}") for i, r in enumerate(e.get("rules", []))]
        waters[wid] = {"rules": rules, "notes": [text(n, f"{wid} note {i + 1}") for i, n in enumerate(e.get("notes", []))]}

    s = src["source"]
    for k in ("title", "url", "inSeason", "validTo", "checked"):
        if not s.get(k):
            errors.append(f"source.{k} is missing")
    if errors:
        sys.exit("steelhead.json:\n  " + "\n  ".join(errors))
    if datetime.date.today().isoformat() > s["validTo"]:
        print(f"WARNING steelhead.json: the Synopsis ended on {s['validTo']}; the page marks the steelhead rules as old", file=sys.stderr)
    return {"source": {k: s[k] for k in ("title", "url", "inSeason", "validTo", "checked")}, "waters": waters}


if __name__ == "__main__":
    d = load()
    print(f"steelhead.json: OK, {len(d['waters'])} fresh waters, {sum(len(w['rules']) for w in d['waters'].values())} rules")
