# D03 · T020 isolated replay · EV-0051

27 December 2026 | Supervisor self-review | Windows x64, CPython 3.12.10. New venv in %TEMP%/ua-p5, pip install -r requirements-core.txt reportlab pymupdf. The last two are optional document tools. Core requirements match the working interpreter. See env.txt in each run for all installed packages.

Executed with the venv interpreter from repository root. Both python tools/replay.py 34 and python -m unittest discover -s tests -q exited successfully (20 tests). HiGHS through SciPy 1.18.1, seed 42 for solves. No change to scope, scenario locks or objective.

Each check starts at registered inputs, including original locked plans for stress tests. Nested parent IDs preserve plan identity. The table counts byte-identical CSVs or individual frozen plan JSON files. No raw download, pixel comparison, elapsed-time comparison or replay of aggregation 032. Failed inputs would stop the chain. Replay copies are QA artifacts only.

The event validator originally rejected terminal run events 87–104. Retained the records and added status, uniqueness and manifest checks. Structural validation now passes.

|Replay|Parent|Identical outputs|Source commit|
|---|---|---|---|
|RUN-20261227-034|RUN-20261227-011|routes.csv|a4ef02c5bc|
|RUN-20261227-035|RUN-20261227-012|times.csv|a4ef02c5bc|
|RUN-20261227-036|RUN-20261227-013|times.csv|a4ef02c5bc|
|RUN-20261227-037|RUN-20261227-014|times.csv|a4ef02c5bc|
|RUN-20261227-038|RUN-20261227-015|coverage.csv, villages.csv|a4ef02c5bc|
|RUN-20261227-039|RUN-20261227-017|plan.json|a4ef02c5bc|
|RUN-20261227-040|RUN-20261227-018|plan.json|a4ef02c5bc|
|RUN-20261227-041|RUN-20261227-019|plan.json|a4ef02c5bc|
|RUN-20261227-042|RUN-20261227-020|plan.json|a4ef02c5bc|
|RUN-20261227-043|RUN-20261227-021|plan.json|a4ef02c5bc|
|RUN-20261227-044|RUN-20261227-022|plan.json|a4ef02c5bc|
|RUN-20261227-045|RUN-20261227-024|all_triples.csv, distance.csv, groups.csv, scores.csv, ties.csv|a4ef02c5bc|
|RUN-20261227-046|RUN-20261227-026|groups.csv, scores.csv|a4ef02c5bc|
|RUN-20261227-047|RUN-20261227-027|groups.csv, scores.csv|a4ef02c5bc|
|RUN-20261227-048|RUN-20261227-028|groups.csv, scores.csv|a4ef02c5bc|
|RUN-20261227-049|RUN-20261227-029|groups.csv, scores.csv|a4ef02c5bc|
|RUN-20261227-050|RUN-20261227-030|groups.csv, scores.csv|a4ef02c5bc|
|RUN-20261227-051|RUN-20261227-031|groups.csv, scores.csv|a4ef02c5bc|
