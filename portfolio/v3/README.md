# UrbanAccess v3 platform

Open `index.html` in a browser. It works offline, in English and Traditional Chinese. Keep this folder next to `portfolio/boards`, which holds the unchanged v2 figures.

| Page | What you can do |
|---|---|
| Model Lab | Switch model, age group, time limit and where people are placed. See coverage by village at 15 minutes. |
| Decision Lab | See how many plans tie for best. Inspect a fixed plan or choose your own three sites. |
| Stress Lab | Test plans in 15 scenarios. The plan and its hash stay the same. |
| Policy Lab | Compare overall and 65+ coverage. Optimization with fairness goals (E4, E5) has not been run. |
| Evidence | Follow each claim to its evidence file, run, commit and figure. |

Scores for your own sites are calculated in the page and are not registered results. The same calculation reproduces all 300 registered plan scores.

Coverage means a clinic could be reached on foot. It does not measure clinic use, capacity or health. Speeds are assumptions, sites are hypothetical, and routes were checked on maps only.

Rebuild and check from the repository root (the check needs Playwright and Microsoft Edge):

```powershell
python -X utf8 tools/v3_figures.py NEW_FOLDER
python -X utf8 tools/v3_site.py portfolio/v3
python -X utf8 tools/v3_site_check.py portfolio/v3
```

`dashboard/v3/` holds the page sources. Files here are generated, except this one.

Data: Taiwan government open data and © OpenStreetMap contributors, ODbL 1.0.
