# D04 · Evidence index and claim audit
T024 · EV-0055 · 27 December 2026 · Supervisor self-review. Run and dataset suffixes below use 20261227. The authoritative tables live under results/runs/RUN-20261227-NNN. Resolve inputs through control/runs.csv → datasets.csv → sources.csv, including source-specific dates and rights.

|Claim scope|Evidence chain|Audit disposition|
|---|---|---|
|CL-001–007|EV-0004, 0050|Matrix consistent with the logged excerpts. No full-text or first-of-kind claim.|
|CL-008–015|RUN 001–003, 005, 007–009, 011 · EV-0011–0013, 0015, 0017–0019, 0021|S001–005 plus CR-004/005 checks on S006–013. Keep 48, 62, 90 and 93 matches as successive stages on the same 95. A snapped-site count of 93 + 167 excludes one unsnapped outside location retained in the 261-site E1 comparison filtered from 379 records. Internal route comparisons cannot establish walkability.|
|CL-016–018 · D01 p1 and Model Lab|RUN 012–015 · DS 025–029 · EV-0024/0026|Each village contributes once per age. A1 has 1,434 unreachable pairs out of 48,327. Denominators stay at 271,482 and 116,147 or their filtered subsets. Older coverage count changes from 109,017 to 99,001.|
|CL-019–022 · D01 Fig 1 and Decision Lab|RUN 017–022 plan.json, 024 · DS 030–034 · EV-0029–0036|HiGHS, B3, K=3, zero gap. Subtract B0 352,865 to get 1,927 / 11,962 / 16,524. First A1 and A2 share one of five distinct sites, mean matched distance 926.55 m. Wanhua older denominator 43,772. Alternative A1 reaches 33,401 versus 36,196 there. Exclude retired RUN 023. B0 regret stays blank.|
|CL-023–027 · D01 Fig 2 and Stress Test|RUN 025–033 · DS 035–049 · EV-0039–0048|Six scenario optima, zero gap. Match first plans by SHA-256. Divide residential oracle by 10,000 before computing percentage points. Each mean uses six tests. Housing ties and 10-minute age disparity retained. E3 does not test every tied triple.|

**Review procedure.** python tools/audit.py passed. It compares all seven embedded CSV arrays, six plans, E1 village totals, E2 gains, age and district ratios, E3 fixed hashes, oracle scaling, the full matrix and summary extrema and means. python tools/check_view.py passed both widths. The PDF pages were rendered and checked against the E2 scores and E3 summary. Figure bars start at zero. Identifiers, displayed percentages and percentage-point units were reviewed alongside the registrations. D01 owner review is a separate checkpoint.

**Interpretation.** The A2 benchmark is an assumption. Spatial aggregation, incomplete outside locations, different dates, tied choices and hypothetical speeds limit inference. There is no measured service use, causal benefit or citywide extrapolation. See [E2](P3_E2_2026-12-27.md) and [E3](P4_E3_2026-12-27.md) for the experiment narrative.
