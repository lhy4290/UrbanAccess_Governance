# UrbanAccess · Decision Experiments v2

Local only. Unzip all folders, open decision/index.html in Edge. Keep boards beside decision. Optional local preview from the extracted root with python -m http.server 8080 --bind 127.0.0.1 then http://127.0.0.1:8080/decision/ . No credentials, package install or network needed to view. External attribution links require network access.

1. Overview lets you toggle clinics, candidate points and demand origins. Zoom with the wheel, drag to pan and click a village.
2. Model Lab compares walking assumptions. Select an approved speed/model pair. Change age, district or time, compare maps or inspect differences. Escape exits full screen. Coverage CSV includes all ages and models for the selected area and time.
3. Decision Lab loads verified plans for the chosen model. Budget, objective and pooled population are locked. Compare all plans or one. Candidate search uses Site ID. Freeze creates an immutable session copy with a LOCAL identifier. Save JSON before closing. Reloading clears copies. The download is a record, not an importable research run.
4. Send a frozen first plan to Stress Test Lab, or inspect registered first plans directly. Each cell selects an archived case and plan. The CSV contains all 18 rows. Equal-weight means are descriptive only. Alternative examples have no stress results.
5. Policy Lab shows B3 performance and draft definitions. CR-017 permits design only.
6. Evidence contains original figure attachments, claims, registry information and limitations.

## Reproduction in the existing authorised project

Use the existing Windows Python 3.12 research environment and Microsoft Edge. For a clean environment use python -m venv .venv then activate it and install the pinned project requirements with python -m pip install -r requirements-core.txt . Ensure Playwright, pyshp, NumPy, Matplotlib and Shapely are available in this environment.

    python tools/project_control.py validate
    python tools/audit.py
    python -m visualization.verify
    python -m research_web.export portfolio/replay-v1
    python -m dashboard.build portfolio/replay-v2
    python -m dashboard.check portfolio/replay-v2

Compare the first replay with portfolio/research. The v2 build deliberately reads the verified v1 assets, then resolves official plan and configuration hashes. Use a fresh destination. No optimisation is launched. The source checkout is required for reproduction. If distribution is later authorised, preserve the directory layout and UTF-8 MIME types on a static host after owner and licensing review. No public release is authorised here.

Map data © OpenStreetMap contributors under ODbL. https://www.openstreetmap.org/copyright . Other source terms appear in Evidence.
