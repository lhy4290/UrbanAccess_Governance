# UrbanAccess | Research visualization
V0–V5 • UA-GIS 1.0 • internal supplement to D04 • 28 December 2026

Start with portfolio/boards/index.html. The boards use English labels. The gallery supplies the Traditional Chinese place names and reading guide. See figures.json for the ID, file SHA-256, inputs, run configuration hashes, code commit and UTC generation time for each output. The last three digits on the sheets refer to 20261227 research runs. Water extraction and export checks use RUN-20261228-001 and 002.

## Rebuild from the local repository
Use Python 3.12.10 on Windows x64 with the registered inputs in place. Run from the repository root with UTF-8 enabled. Use an unused directory. The output package is a review copy and omits source datasets, Git history and the governed workspace.

```powershell
python -m pip install -r requirements-core.txt
python -m pip install pymupdf==2.2
python -X utf8 tools/project_control.py validate
python -X utf8 -m visualization --out review-copy
python -X utf8 -m visualization.verify review-copy
```

The first export takes its input versions from control/*.csv and checks hashes. A later check does not append to study registries. Use the read-only replay option above. For a new formal revision, register new task, run and evidence identifiers and bind the version-specific export IDs in __main__.py before committing. Never overwrite an accepted directory. Generation timestamps and local paths in the ledgers can differ. The 16 figure files are compared byte for byte. Exact file parity depends on the pinned environment and fonts. The retained publisher metadata uses a fixed SOURCE_DATE_EPOCH for determinism. figures.json is authoritative for the generation timestamp.

## Design and limits
See PLAN.md for inset criteria. Board 01 uses primary links, secondary plus tertiary, then remaining walkable edges. The two inset centres use the nearest origin to each district centroid. Board 04 uses the lowest numeric candidate ID for each specified membership class. Frame-edge symbols are suppressed when they would be truncated. Cross-border context is incomplete. Only located pilot clinics are marked. Thematic areas represent village origins and do not imply uniform reach at every dwelling.

The water layer is a contextual extract of S005, © OpenStreetMap contributors, ODbL 1.0, Geofabrik 26 Dec 2026. It uses the same EPSG:3826 frame as the maps. Only valid simple closed water ways and river, stream and canal lines are included. Multipolygon relations are not assembled. The extract never enters network routing. To inspect the transformation see water.py and DS-20261228-001. To rebuild that layer in isolation call visualization.water.extract with the registered PBF path, the parsed style.json and a fresh destination CSV. The production water command appends run records and is reserved for separately authorized data revisions.

Government inputs include Taipei City Government, NLSC and NHI. Source-specific versions and terms are in control/sources.csv and datasets.csv. Preserve attribution. No external publication, submission or transfer authorized.
