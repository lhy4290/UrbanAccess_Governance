# UrbanAccess v3: repository guide

D03-V3 · 29 December 2026. This is a local Git repository. It has not been published.

## What to open first
| Purpose | File |
|---|---|
| Research brief (3 pages) | [Brief-v3.pdf](../portfolio/v3/Brief-v3.pdf) |
| Interactive platform (offline) | [index.html](../portfolio/v3/index.html) |
| Literature comparison | [T084_literature_matrix.md](T084_literature_matrix.md) |
| Rules fixed before testing | [PROTOCOL_LOCK_v3.0.md](PROTOCOL_LOCK_v3.0.md), [V3.json](../configs/V3.json), [V3_frozen.json](../configs/V3_frozen.json) |
| Results and verdicts | [T080_robustness.md](T080_robustness.md) |
| Claims and evidence | [claims.csv](../control/claims.csv), [evidence.csv](../control/evidence.csv) |

## Set up
Python 3.12 on Windows. Use a full clone, because older evidence is read from Git history.

```powershell
python -m pip install -r requirements-core.txt
python -m pip install -r requirements-browser.txt   # only for the platform check and the brief; also needs Microsoft Edge
```

## Run
| Command | Does | Needs raw data |
|---|---|---|
| `python -X utf8 -m unittest tests.test_v3` | Tests the v3 method on synthetic data | No |
| `python -X utf8 tools/v3_verify.py independent` | Recomputes plan coverage in H1–H7 with a second method | No |
| `python -X utf8 tools/v3_verify.py replay NEW_FOLDER` | Repeats every v3 run and compares the files. Use a clean clone | Yes |
| `python -X utf8 tools/v3_summary.py NEW_FOLDER` | Rebuilds the result tables and verdicts | No |
| `python -X utf8 tools/v3_figures.py NEW_FOLDER` | Redraws the four figures | No |
| `python -X utf8 tools/v3_site.py portfolio/v3` | Rebuilds the platform | No |
| `python -X utf8 tools/v3_site_check.py portfolio/v3` | Checks the platform in Edge | No |
| `python -X utf8 tools/v3_brief.py portfolio/v3` | Rebuilds the brief. The PDF stores its creation time, so its hash changes | No |
| `python -X utf8 tools/project_control.py validate` | Checks every registry link and file hash | Yes |

## Data and licences
Raw snapshots are not in Git. Sources, dates, hashes and licences are listed in [sources.csv](../control/sources.csv) and [datasets.csv](../control/datasets.csv). Restore the files to the listed paths before running commands that need them.

- Population, village boundaries and clinic registers: Taiwan open government data. Credit the issuing agency.
- Streets, buildings and candidate sites: © OpenStreetMap contributors, [ODbL 1.0](https://www.openstreetmap.org/copyright). Data derived from them stays under ODbL.
- The code has no licence yet. Iris Liu must choose one before publication.

## Limits
Runs were repeated by the same AI assistant on the same computer. No other person has reproduced them. Version 2 files stay unchanged, and [T025_repository.md](T025_repository.md) covers them.
