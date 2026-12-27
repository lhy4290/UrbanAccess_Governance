# D03 · Local reproduction guide
T025 · EV-0056 · Windows x64 · CPython 3.12.10 · G1 RC1 + CR-003–005. The analysis scripts and isolated replay were tested at a4ef02c5bc. The dashboard, brief and audit are archived at d7b119f. The later replay wrapper assigns new run dates and preflights 18 unused IDs. See git log for the exact local commit. No remote is required.

### Read and verify
Extract the whole tree. Open portfolio/Dashboard.html directly. Browser reads are offline. The Evidence tab uses relative links. Use the repository root in PowerShell.

```powershell
python -m venv .venv
$py = ".venv\Scripts\python.exe"
& $py -m pip install -r requirements-core.txt
& $py -X utf8 -m unittest discover -s tests -q
& $py -X utf8 tools/audit.py
```

The tests use isolated fixtures. The audit reads registered processed results. Neither needs raw downloads. See [the executed replay](T020_replay.md) for the command, outputs and version comparison. The original 18 reruns occupy 034–051. To repeat in a **fresh local Git clone** with clean source, a single writer and available IDs, run the following. A ZIP alone lacks Git history.

```powershell
& $py -X utf8 tools/replay.py 52
```

This appends run and event records in the clone. It reproduces E0 path checks, E1 travel and estimates, E2 solutions and common scoring, and all six E3 tests from registered intermediate snapshots. Original plan names inside comparison folders preserve hashes. A mismatch stops the replay. Inspect log.txt and manifest.json. Keep failure records and use new IDs. Full validation requires the raw snapshots below. Run python -X utf8 tools/project_control.py validate and python -X utf8 tools/project_control.py report --write after restoring them. Never mark a missing snapshot as present.

### Restore inputs and track versions
Use control/sources.csv for URLs, providers and terms, configs/G1_versions.json for locked sizes and dates, and control/datasets.csv for exact paths and SHA-256. Restore authorized archived DS-20261227-001 through 005 in data/raw. On an empty staging copy, python tools/p1_fetch.py attempts the original URLs. They can change. Verify each file with Get-FileHash -Algorithm SHA256 before importing. If unavailable, retain the missing-data limitation. A newer release needs new snapshots, review and run IDs. See configs/CR004.json and CR005.json for the restricted address and entrance checks. Retain only public clinic matches. Do not archive household address data. Use runs.csv command and code_commit fields for historical processing order. Review historical failures and the superseded 023 before any new experiment.

### Scope and rights
Taipei City, NLSC and NHI government data S001–004 and city address data S006 follow their registered Government Open Data License terms. Network © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0, via Geofabrik. Preserve attribution and evaluate database sharing obligations before distribution. S007–013 are fact checks with no redistribution permission assumed. No general code license granted here. Keep the tree and review ZIP internal. Public Git, external contact and submission require separate Iris authorization.

### Presentation tools
For a separate disposable rendering copy install reportlab==5.2.0 and playwright==1.66.0 alongside requirements-core.txt and use installed Edge. Run tools/brief.py, tools/dashboard.py and tools/check_view.py via Python. They write presentation files. Never regenerate over accepted evidence. Compare with the original and reopen affected work for reviewed changes. The dashboard uses no CDN. P1.json and E3.json record scenario settings, including solver seed 42 and 300 seconds. Check the run-specific config for exact settings.
