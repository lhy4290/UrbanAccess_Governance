# UrbanAccess · D05 local platform v1

Extract the entire ZIP. Open research/index.html in Microsoft Edge. Keep boards/ beside research/. No server, login, map API or external fonts are required. Source attribution links leave the archive if clicked.

From the project root use the existing research Python environment with the visualization dependencies, pyshp, Playwright and installed Microsoft Edge.

    python -m visualization.verify
    python tools/audit.py
    python -m research_web.export portfolio/research-replay
    python -m research_web.check portfolio/research-replay

Use a fresh replay directory. The eight generated files should match portfolio/research byte for byte with the same source registries, packages and inputs. The exporter depends on visualization.bind and frozen research inputs in this repository. The distribution includes only the static output and supporting boards. For local HTTP preview run the following inside the extracted directory, then visit http://127.0.0.1:8080/research/ .

    python -m http.server 8080 --bind 127.0.0.1

For a future authorised static deployment retain the two sibling directories and serve UTF-8 HTML, CSS, JS, PNG, SVG and PDF over HTTPS. Review attribution, redistribution rights, map extracts, institution names and embedded registry fields first. No public deployment, GitHub push or submission is authorised.

## Reading the results

Start in Overview. Select a model and follow its link to Decision Lab. Select a site ID to zoom. Changing the evaluation keeps site IDs fixed. Alternative examples have reference scores only. Experiment Lab compares first plans and switches to existing coverage for district and age-specific limits. CSV fields ending in ratio and adult/older shares are proportions. Fields ending in pp are percentage points. Existing coverage counts use the selected age. Fixed totals and regret always pool both districts and both ages.

Canvas uses EPSG:3826 coordinates rounded for display. Distances, optimisation and scenario results come from the research runs. Only registered adults are represented. Minor streets appear on zoom. The clinic layer covers mapped pilot clinics, whereas eligible outside options can contribute to coverage. Water and streets are contextual extracts. No live routing, E4/E5, real-world utilisation or capacity estimates.

Data credits and versions appear on Evidence and in each figure registry. Map data © OpenStreetMap contributors under ODbL, https://www.openstreetmap.org/copyright .
