# Metro Vancouver Salmon Map

**English** · [Українська](README.uk.md)

An interactive map of where you can fish for Pacific salmon in the BC Lower Mainland, by species and date. It also shows the steelhead rules of the fresh waters.
The page is in English, French and Ukrainian.

**Live map:** https://volkotyk.github.io/bc-salmon-map/ · English [`#en`](https://volkotyk.github.io/bc-salmon-map/#en) · Français [`#fr`](https://volkotyk.github.io/bc-salmon-map/#fr) · Українська [`#uk`](https://volkotyk.github.io/bc-salmon-map/#uk)

![Demo: pick a species, a date and a licence, open a river, get directions, switch to the dark theme and to French](docs/screenshots/demo-en.gif)

> **Not an official source.** Rules change through DFO fishery notices. Always check the
> [DFO pages](#data-sources) before you fish. River section boundaries on the map are approximate.

## How to use

1. **Pick a species** (or *All open*). The map colours every water by what you can keep on that day; the card below shows how the fish looks.
2. **Pick a date.** The map and the list switch to the rules in force on that day. *Today* brings you back.
3. **Pick your licence:** *Freshwater*, *Tidal* or *Both*. Waters that need the other licence fade out.
4. **Click a river, a lake or a tidal subarea** (on the map or in the list) for its full rule table, fishery notices and recent reports.
5. **Click any spot on the map** for its coordinates and directions there in Google Maps.
6. **Save a fishing spot** with *Save to my spots* in the popup of a point or a water. Give it a name and a note; the *My spots* list is in the panel.
   On the water, the **location button** under the zoom buttons shows where you are: click the blue dot, then *Save to my spots*.
7. **Search the map** with the magnifier button under the zoom buttons: type a place, a water, a subarea (`29-3`) or coordinates, then press Enter.
8. **Switch the theme and the language** with the moon / sun button and **EN · FR · UA** at the top of the panel.

| Water popup | Species card |
|---|---|
| ![Capilano River popup with the rule table and recent reports](docs/screenshots/popup-en.png) | ![Chum selected: identification card, and only tidal subareas open](docs/screenshots/species-en.png) |

| Dark theme | In French |
|---|---|
| ![The map in the dark theme](docs/screenshots/dark-en.png) | ![French interface with the Chilliwack / Vedder River popup](docs/screenshots/french.png) |

| Phone | Phone, water popup |
|---|---|
| <img src="docs/screenshots/phone-en.png" width="260" alt="Phone layout: map with the panel as a bottom sheet"> | <img src="docs/screenshots/phone-popup-en.png" width="260" alt="Phone layout: Capilano River popup"> |

The screenshots show the built-in outline map; the live site draws the same layers over OpenStreetMap tiles.

## What it shows

| Layer | Content | Source |
|---|---|---|
| Rivers and lakes (lines) | 23 waters of DFO **Region 2 – Lower Mainland** with salmon openings, limits, gear rules, sections | DFO freshwater salmon table |
| Steelhead (the same lines) | Steelhead quota, catch-and-release waters, closures and gear rules of the same 23 fresh waters. The map has no steelhead rules for tidal waters | [BC Freshwater Fishing Regulations Synopsis 2025–2027, Region 2](https://www2.gov.bc.ca/assets/gov/sports-recreation-arts-and-culture/outdoor-recreation/fishing-and-hunting/freshwater-fishing/region_2_lower_mainland.pdf), kept by hand |
| Tidal subareas (shaded) | All 31 subareas of DFO **Areas 28 and 29**: Howe Sound, Burrard Inlet, Strait of Georgia, tidal Fraser | DFO tidal pages + DFO PFMA subarea boundaries |
| Seasonal closure | Mouth of the Fraser River salmon closure (Aug 1 – Sep 30), drawn from the DFO coordinates | DFO Area 29 page |
| Running now (panel) | Daily catch of the Fraser test fisheries: Albion for Chinook, Chum and Coho, Whonnock and Qualark for Sockeye (and Pink in pink years). Each row: last sample, 7-day total, trend, 28-day bar strip. The newest tackle shop reports with the species and map waters they name; a water button flies the map to that water | [DFO Albion test fishery](https://www.pac.dfo-mpo.gc.ca/fm-gp/fraser/albion-eng.html), [PSC test fishing results](https://www.psc.org/publications/fraser-panel-in-season-information/test-fishing-results/) (PDF tables), [Pacific Angler Friday Fishing Report](https://www.pacificangler.ca/blogs/learn), [Fred's Custom Tackle fishing reports](https://fredscustomtackle.com/pages/fishing-reports), Reddit [r/fishingBC](https://www.reddit.com/r/fishingBC/) and [r/chilliwack](https://www.reddit.com/r/chilliwack/) (public feeds); Instagram and TikTok hashtags and the public Facebook group *Vedder River Chilliwack Fishing Report* through [Apify](https://apify.com/) scrapers |
| Water level | The last 14 days of water level (hourly) at the ECCC gauge of 12 rivers: level now, flow, change in 24 hours, 14-day line. A round badge marks each gauge on the map; its popup has the level and the gauge coordinates. The water popup and the *Water levels* block of the running-now panel (rivers open today) have a *Show the gauge on the map* button | [ECCC real-time hydrometric data](https://wateroffice.ec.gc.ca/) (OGC API `api.weather.gc.ca`, provisional) |
| Base map | Real OpenStreetMap tiles when the host allows them; otherwise a built-in outline map (coastline, lakes, rivers) | OpenStreetMap |

Features:

- Filter by species: Chinook, Coho, Chum, Pink, Sockeye, Steelhead (French and Ukrainian names show the English DFO name next to them when it differs). *All open* counts the five salmon species only.
- Steelhead: the fresh waters are coloured by the hatchery steelhead quota, catch-and-release and closures on the selected date. A rule for a part of a river (for example *Tamihi Rapids Bridge to Vedder Crossing Bridge*) shows in the popup under that part; the line keeps the colour of the open parts. Tidal subareas stay as faint outlines, because the map has no steelhead rules for tidal waters.
- Species identification card: pick a species to see drawings of the sea phase and the spawning phase, plus the key marks (gums, tail spots, colours).
- Pick a date: the map and list show the rules in force on that day, including ranges that cross New Year.
- Licence switch: *Both*, *Freshwater* (BC Freshwater Fishing Licence) or *Tidal* (BC Tidal Waters Sport Fishing Licence). With one licence, the list and the summary show only the waters it covers; the other waters stay on the map as faint outlines, and their popup names the licence they need. The choice is remembered.
- Colours: Chinook + Coho, Chinook only, Coho only, release only, closed, closure. A click on a legend row hides or shows that layer on the map.
- Click any water for the full rule table, notes and fishery-notice links.
- Click anywhere on the map for its coordinates and a **Google Maps directions** / OpenStreetMap link.
- **My spots** with no account and no server: *Save to my spots* in the popup of a point, a water or a limit puts the spot on the map (a pin) and in the *My spots* list in the panel. The spot popup edits the name and the note and saves at each key press; a spot saved from a water popup links to the rules of that water. Delete needs a second press. The spots stay only in the `localStorage` of this browser (up to 200 spots); open tabs stay in sync. *Copy the link to my spots* gives an address with `?spots=` (base64url JSON): a backup, and a way to move the spots to another device or to give them to another angler. The page adds the spots of a link only after the viewer agrees, and skips spots at the same coordinates. Safari can delete site data when the site is not opened for 7 days, so keep the link.
- **My location:** the button under the zoom buttons shows a blue dot at your GPS position with its accuracy circle; the first fix moves the map there. A click on the dot opens a popup with *Save to my spots*. A second click on the button stops the tracking. The position stays in the page: the site does not store or send it.
- **Search:** the magnifier button under the zoom buttons. Coordinates (decimal, degrees-minutes-seconds, N/S/E/W, a pasted Google Maps link), subarea codes (`29-3`) and map waters are found in the page, with no network. Other place names go to [Nominatim](https://nominatim.org/) (OpenStreetMap, no key) only on Enter, at most once a second, only inside the map area; the page keeps the results for the session.
- **Updates itself:** every day GitHub Actions reads the three DFO pages and republishes the map with the new rules. The page shows when DFO was last checked and when the rules last changed.
- "Running now" panel, rebuilt every day: which salmon the DFO and PSC test nets on the Fraser catch, and links to recent tackle shop reports. A speech-bubble pin marks each water that a report of the last 21 days names (the number is the report count); the water's popup lists those reports under its rules. The page keeps only titles, dates, links and species tags, not the report text. A species named in a report does not mean it is open. Reddit is read from the public feeds of r/fishingBC and r/chilliwack (no API key): a post counts only when it names a map water, salmon and a catch word, and its title is not a question. Instagram, TikTok and the Facebook group are read through Apify scrapers once a day, with the same filter (see "Social posts through Apify"). Add a post that the filter skips by hand.
- EN / FR / UA switch (also `#en` / `#fr` / `#uk` in the URL; the choice is remembered). English is the default. Light and dark themes: the page follows the system theme; a small sun / moon button next to the language switch changes it, and the page remembers the choice until it equals the system theme again.
- Foldable blocks: a click on a block title folds "Running now", its report list, each district group and the report list in a popup. The page remembers the folded blocks.
- Mobile first: on a phone the map fills the screen and the panel is a bottom sheet. Drag the sheet or tap its handle: the short position shows the species and the date, the middle position adds the list, the tall position shows everything. From 768 px wide the panel is a sidebar.

## Repository layout

```
.github/workflows/pages.yml   daily + on push: update rules from DFO, commit changes, fetch the running-now data and the water levels, build index.html, deploy to Pages
.github/workflows/pr-preview.yml   pull requests: fetch the running-now data and the water levels (strict: a failed source fails the check, but a source that answers HTTP 429 or 5xx is a warning only), build index.html, attach it as the site-preview artifact; no deploy
README.uk.md          this file in Ukrainian
docs/screenshots/      README screenshots and the demo GIFs (English and Ukrainian)
docs/architecture.md   C4 diagrams: where the data come from, automatic or by hand
dfo/
  update.py             reads the DFO pages, parses the tables, validates, writes build/rules.json + build/status.json
  catalog.py            hand-kept knowledge: DFO names -> map lines, group names, Ukrainian and French wording
  htmltable.py          small HTML table reader (rowspan/colspan)
  snapshots/            plain text of the salmon part of each DFO page (git history shows what DFO changed)
build/
  template.html         page source: markup, CSS, JS, EN/FR/UA interface texts
  rules.json            fishing rules parsed from DFO (generated; readable diffs in git)
  status.json           last rules change, and "pending" when an update was blocked
  leaflet.css           Leaflet 1.9.4 CSS (inlined at build time; Leaflet JS loads from cdnjs)
  geo.json              map geometry: land, rivers, lakes, tidal subareas
  sub.geojson           DFO PFMA subareas for Areas 28–29 (raw)
  species/*.webp        species images (WDFW photos and public-domain drawings), inlined into the page; fetch_species.py makes them
  fetch_reports.py      DFO/PSC test fisheries + shop report feeds + Reddit + Apify scrapers -> reports.json (a failed source keeps its previous data)
  reports.json          running-now data (generated; committed when the data change, so git history is the daily snapshot)
  fetch_hydro.py        ECCC real-time water level, last 14 days, hourly -> hydro.json (a failed gauge keeps its previous data)
  hydro.json            water level data (generated; committed with reports.json)
  manual/reports.csv    reports added by hand (see "Add data by hand")
  manual/steelhead.json steelhead rules, kept by hand from the provincial Synopsis (see "Steelhead rules")
  steelhead.py          checks manual/steelhead.json against rules.json; assemble.py stops on a wrong file
  watch_steelhead.py    daily: compares the gov.bc.ca in-season changes and the Region 2 PDF with the reviewed baseline
  manual/testfish.csv   test-fishery or count rows added by hand
  smoke.py              opens index.html in headless Chrome; CI does not publish a page that fails at the start
  *.py                  geometry fetch + build scripts, assemble.py
```

## Add data by hand

Use this for a report or a table that no automatic source covers: a forum post, a message from an angler,
a count table from another site. The column rules are in the comment lines at the top of each file.

1. Add one row to `build/manual/reports.csv` (a report) or `build/manual/testfish.csv` (daily counts):
   ```
   2026-09-21,FishingWithRod,Coho on the lower Vedder,https://www.fishingwithrod.com/...,coho,Vedder
   ```
   Species can be English or Ukrainian (`coho` or `кижуч`); waters can be a name (`Vedder`, `Capilano River`),
   an id from `build/rules.json`, or a tidal subarea (`28-8`). Separate several values with `;`.
2. Check it locally: `cd build && python fetch_reports.py --strict && python run_all.py --page`.
   A bad row prints a warning with its line number and is left out.
3. Commit the CSV and push (or open a pull request: the PR check turns red on a bad row).
   The next run puts the row into `reports.json` and on the map, marked *added by hand*.

A report shows for 21 days, a count row for 28 days, as the automatic data do. The rows stay in the CSV and in git history.
Rows for Albion, Whonnock and Qualark are refused, because those sites are collected automatically in other effort units.

## Steelhead rules

Steelhead in fresh water is a provincial fishery, not a DFO one, so `dfo/update.py` does not read it.
The rules come from the [BC Freshwater Fishing Regulations Synopsis 2025–2027, Region 2](https://www2.gov.bc.ca/assets/gov/sports-recreation-arts-and-culture/outdoor-recreation/fishing-and-hunting/freshwater-fishing/region_2_lower_mainland.pdf) (pages 21–26)
and stay in `build/manual/steelhead.json`, kept by hand:

- `regional` is the Region 2 quota (2 hatchery steelhead over 50 cm a day, release wild steelhead). Every fresh water gets it, except a water with `"regional": false`.
- `waters` has the exceptions of the Synopsis table: closures, catch-and-release, bait bans, night closures. A rule with `where` is for a part of the water.
- `source.validTo` is the end of the Synopsis (2027-03-31). After that day the page shows a warning in the steelhead view, and the build prints a warning.

To change a rule: edit the file, set `source.checked` to the day of the check, run `cd build && python steelhead.py && python run_all.py --page`.
A wrong file (an unknown water, a bad date, a missing translation) stops the build with the reasons.

**Daily check.** `build/watch_steelhead.py` runs in the deploy workflow. It does not change the rules; it compares two sources with `watch`, the reviewed state in the same file:

| Source | Check | Cost |
|---|---|---|
| [In-season changes](https://www2.gov.bc.ca/gov/content/sports-culture/recreation/fishing-hunting/fishing/fishing-regulations), tables *Provincial level* and *Region 2* | The rows (water, change, effective date) against `watch.inSeason` | One HTML page |
| Region 2 PDF | `Last-Modified` of a HEAD request; only when it differs, a download and SHA-256 against `watch.pdf` | One HEAD request; ~0.7 MB on a change |

- **A change** (a new or a removed row, a new PDF): the workflow opens an issue labelled `steelhead-update` with the rows, and the page shows a warning in the steelhead view.
  Review the change, update the rules if it concerns a water of the map, then replace `watch` with the output of `cd build && python watch_steelhead.py --baseline`, set `source.checked`, push, and close the issue.
- **A source that the script cannot read** (a table or its header is missing, a row has not 3 cells, HTTP 4xx, the PDF has no `Last-Modified`): the workflow opens an issue, and the `steelhead-watch` job fails, so the run is red. The deploy does not wait for that job, so the salmon rules still update.
- **A source that does not answer** (timeout, HTTP 429 or 5xx): a warning only; the next run checks again.
- One issue per problem: the issue title ends with a fingerprint of the change, and the workflow does not open a second issue with an open title.
- Test without the network: `python watch_steelhead.py --page saved-page.html` (the PDF is not checked then).

Python standard library only for everything that runs in GitHub Actions; `build/requirements.txt` is only for rebuilding the geometry.

## Social posts through Apify

`build/fetch_reports.py` starts three [Apify](https://apify.com/) scrapers, waits for them and reads their posts:

| Source | Apify actor | What it reads | Cost cap of a run |
|---|---|---|---|
| Instagram | `apify/instagram-hashtag-scraper` | 20 newest posts of each hashtag: #vedderriver, #chilliwackriver, #capilanoriver, #squamishriver, #harrisonriver | $0.30 |
| TikTok | `clockworks/tiktok-scraper` | 20 videos of the last 3 days of each hashtag: #vedderriver, #chilliwackriver, #capilanoriver | $0.15 |
| Facebook | `apify/facebook-groups-scraper` | 30 newest posts of the last 3 days of the public group *Vedder River Chilliwack Fishing Report* | $0.15 |

- The scrapers run only on the first daily run (15:23 UTC) and on a manual run from the Actions tab. Other runs, pull requests and local builds keep the posts of the previous snapshot. At most $0.60 a day, about $18 a month.
- A post counts when it names a map water (in the text or a hashtag of `TAG_WATERS`) and a species, salmon or a catch word, and its first line is not a question. A Facebook group post that names no water is a Vedder post.
- The page keeps the first line of the post (without hashtags, mentions and links), the date, the link and the tags. It does not keep the author name.
- A post that is also a row of `manual/reports.csv` shows once, with the title from the CSV.
- A failed scraper is a warning; its posts of the previous snapshot stay.

Setup (one time): in the Apify console open *Settings → API & Integrations* and copy the API token. In the GitHub repository open *Settings → Secrets and variables → Actions* and add a secret `APIFY_TOKEN` with that token. To change the hashtags, the group or the cost caps, edit `SOCIAL` and `TAG_WATERS` in `build/fetch_reports.py`.

## Automatic DFO updates

Every day at 15:23 UTC (08:23 Pacific daylight time), on every push, and on demand from the Actions tab,
`dfo/update.py`:

1. downloads the Region 2, Area 28 and Area 29 pages;
2. reads the tables: freshwater waters, sections, species, dates, limits, fishery notices; tidal species limits by subarea, gear restrictions, the Fraser mouth closure, and every other restriction as a popup note;
3. validates everything against `dfo/catalog.py`;
4. writes `build/rules.json`; the workflow commits it and republishes the map.

**Safety check.** If DFO shows something the updater does not understand — a water that has no line on the map,
an unreadable date, a new limit wording, a changed table layout, a changed Fraser-mouth boundary — the map keeps the
previous rules, shows a red *"DFO: changes pending"* warning, and the workflow opens an issue labelled `dfo-update`
with the reasons and the text diff. Fix `dfo/catalog.py` (for example add the new water and its Ukrainian and French names), push,
and the next run publishes the new rules and clears the warning. A limit wording without a Ukrainian or French
translation does not block: it is shown in English.

To test the parser without the network: `python dfo/update.py --cache` (reuses `dfo/cache/`, saved by the last online run).

**Table gaps.** The map follows the DFO table. The table can drop a row while its fishery notice is not cancelled, and the updater
cannot see this, because it reads the table and not the notices. When a person finds such a gap, add it to `TABLE_GAPS` in
`dfo/catalog.py`: the water stays closed for that species, and its popup shows a note. The note goes away when DFO restores the row
or when the notice ends.

The bot commits to `main`, so run `git pull` before your next push. GitHub pauses scheduled workflows after 60 days
without repository activity; re-enable the workflow from the Actions tab if that happens.

## Rebuild

Needs Python 3.10+.

```bash
pip install -r build/requirements.txt
cd build
python run_all.py            # download OSM + DFO data, rebuild everything (several minutes; Overpass can be slow)
python run_all.py --offline  # rebuild from raw files already downloaded
python run_all.py --page     # only re-assemble index.html after editing template.html
```

`index.html` (single file, ~0.9 MB with the inlined species drawings, no backend) is a build output and is not committed. GitHub Actions assembles and publishes it.

Pipeline: `osm.py` (river/lake geometry) → `fetch_coast.py` (coastline) → `fetch_subareas.py` (DFO subareas) → `fetch_reports.py` (running-now panel) → `fetch_hydro.py` (water levels) → `build_geo.py` → `build_tidal.py` → `assemble.py`. `fetch_species.py` runs only when a species image changes (argument: the path to the *BC Wild Salmon Identification Guide* PDF); its output `species/*.webp` is committed.

### Local preview

`python dfo/update.py` (or `--cache`), then `cd build && python run_all.py --page`, then `python -m http.server` in the repo root and open `http://localhost:8000/`.

## Hosting

`index.html` is a static file. It works on GitHub Pages or any static host (free plan, public repo; limits: 1 GB site, ~100 GB/month soft bandwidth).

- **Normal web host:** the page loads [OpenStreetMap standard tiles](https://operations.osmfoundation.org/policies/tiles/) (no key; attribution shown; the browser sends the required Referer) and hides its own vector base. The dark theme inverts the tiles with a CSS filter.
- **Where external images are blocked** (for example the claude.ai artifact viewer): tiles fail, and the page keeps its built-in vector map.
- **Opened from disk (`file://`):** OSM may refuse tiles without a Referer; the page then keeps the vector map. Serve it locally instead: `python -m http.server` and open `http://localhost:8000/`.
- Directions use a plain link to Google Maps, so no Google API key is needed.
- Place search uses the public [Nominatim server](https://operations.osmfoundation.org/policies/nominatim/) (no key). Its policy allows light use: at most 1 request per second, no search-as-you-type, visible OSM attribution, a Referer from the browser. Where the network is blocked, coordinates and map waters still work.

Other basemap options (checked September 2026):

| Option | Key | Free use | Notes |
|---|---|---|---|
| OpenStreetMap standard tiles (current) | none | light use, no SLA | may block abusive clients without notice |
| CARTO basemaps | required since 2026 (free, no account) | 5M tile requests/month non-commercial | without a key the tiles show an "API KEY REQUIRED" watermark |
| MapTiler / Stadia Maps / Thunderforest | required, restrict by domain | 100k–200k requests/month | good upgrade path if OSM blocks traffic |
| Google Maps (Map Tiles API or JS API + GoogleMutant) | required, billing account with a card | 10k map loads / 100k tiles per month | adds billing risk for no benefit here |

Free static hosts that work the same way: GitHub Pages, Cloudflare Pages, Netlify, Vercel (Hobby, non-commercial).

## Data sources

The C4 diagrams in [docs/architecture.md](docs/architecture.md) show which data come in automatically and which by hand.

- BC Freshwater Fishing Regulations Synopsis 2025–2027, Region 2 – Lower Mainland (steelhead): https://www2.gov.bc.ca/assets/gov/sports-recreation-arts-and-culture/outdoor-recreation/fishing-and-hunting/freshwater-fishing/region_2_lower_mainland.pdf (checked 2026-12-12)
- DFO, Region 2 – Lower Mainland freshwater salmon: https://www.pac.dfo-mpo.gc.ca/fm-gp/rec/fresh-douce/region2-eng.html (as of 2026-09-16)
- DFO, Area 28 tidal: https://www.pac.dfo-mpo.gc.ca/fm-gp/rec/tidal-maree/a-s28-eng.html (as of 2026-09-01)
- DFO, Area 29 tidal: https://www.pac.dfo-mpo.gc.ca/fm-gp/rec/tidal-maree/a-s29-eng.html (as of 2026-09-05)
- DFO Pacific Fishery Management Subareas 1:50K: https://egisp.dfo-mpo.gc.ca/arcgis/rest/services/Pacific/DFO_BC_PFMA_SUBAREAS_50K_V3_1/MapServer
- OpenStreetMap contributors (ODbL 1.0), via the Overpass API: coastline, rivers, lakes
- Basemap tiles: © OpenStreetMap contributors, served by the OpenStreetMap Foundation
- Place search: Nominatim, © OpenStreetMap contributors (ODbL 1.0)
- Sea-phase species photos: © Washington Department of Fish and Wildlife, all rights reserved, from the *BC Wild Salmon Identification Guide* chart. WDFW allows non-commercial, informational copies with its notice (https://wdfw.wa.gov/privacy): "This is a reproduction of a Washington Department of Fish and Wildlife document and is not the official document or regulations of the Washington Department of Fish and Wildlife. The accuracy of the reproduction cannot be guaranteed by WDFW."
- Spawning-phase species drawings (public domain, via Wikimedia Commons): U.S. Government Printing Office pamphlet *Lake Washington Ship Canal Fish Ladder* (1996) for Chinook, Coho and Sockeye; Timothy Knepp, U.S. Fish and Wildlife Service, for Pink and Chum.

## Licence

Code: MIT, see [LICENSE](LICENSE). Map data in `build/geo.json` is derived from OpenStreetMap and is available under the [ODbL](https://opendatacommons.org/licenses/odbl/). Regulation summaries paraphrase DFO pages; the DFO pages are the authoritative source. Leaflet is BSD-2-Clause. The sea-phase photos in `build/species/*-ocean.webp` are © WDFW and are not under the MIT licence.
