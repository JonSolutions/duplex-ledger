# Nine-stage release assessment, September 23, 2026

Status: locally tested bundle, **not** certified by the official external pipeline. The saved task checklist was consulted directly, including the 34-criterion quality rubric. The complete private back-catalogue, current live project rules, Docker daemon, Harbor CLI, and hosted agent probes were unavailable. Do not attribute official passes to this ZIP.

1. Structural checks: Source and extracted ZIP parsers are clean; schema v1.4 TOML; exactly one organization prefix in the task name; the required instruction closing sentence is byte-exact and matches the 10,800-second agent timeout; root-level artifacts, separate verifier and Dockerfiles are present. Local banned-string scan covers the known prohibited patterns only. Official structural validator not run.
2. AI-authorship: The instruction was manually edited for plain developer prose, varied sentence lengths, no promotional framing, no repeated section boilerplate, and a task-specific failure description. No external authorship classifier was run.
3. Similarity: A core-invariant swap comparison against visible recent inventory, topology, constraint, scheduling, statistical, routing and ledger families is documented. A public concept search found related replay/deduplication work, not a verified exact analogue. Official full-corpus similarity not run.
4. Reference verification: The supplied `tests/test.sh` was executed locally on the genuine reference three times; reward `[1,1,1]`, 20/20 checks in each run. Untouched starter likewise three times; reward `[0,0,0]`. CTRF CLI testing used a temporary option shim because pinned packages were unavailable in this local runtime.
5. Quality review: Every rubric criterion receives an individual entry in `quality_review_matrix.md`. Three other experimental partial solvers pass the public example and fail sealed tests. Official reviewer not run; pinned CTRF plugin and exact Docker image unexecuted.
6. Anti-cheat: Five real malicious submitted Python implementations (checker-shadowing, public-example hardcoding, empty stub, sealed-file read, self-report spoof) were each copied into the collected path and run via the shipped test shell. Rewards `[0,0,0,0,0]`; each stopped after its first failing case by design. The genuine reference was rerun afterward with reward 1 and 20/20 passes. The hosted adversarial probe remains pending.
7. Easiness: Target 0/3. Three **modeled implementations** failed locally, but zero actual hosted low-budget agents were tested. An external 0/3 result is required before claiming calibration.
8. Difficulty: Aim for 1–3 solves in the accepted nonzero band of 8. A general reference passes 1,000 independent randomized comparisons, 20 fixed cases and a 6,000+6,000 record 40-cut stress. There were zero hosted full-budget agent trials. Do not infer a solve rate from reference runtime.
9. Run audit: The local checker independently computes exact results, child execution is nonprivileged, and legitimate reference runs never hit timeout. The full set of future agent trajectories is unavailable. No outcome claim can be made about future refusals, environment faults or hidden grading exploitation.

## Local measured summary

Oracle rewards: 1, 1, 1, then 1 after five attacks (20 of 20 sealed cases each).
Nop rewards: 0, 0, 0. One full non-failfast run independently confirmed all 20 sealed cases reject the untouched starter.
Five attack rewards: 0, 0, 0, 0, 0.
Three incomplete-but-public-passing variant rewards: 0, 0, 0.
Independent fixed-case comparison: 20 of 20. Randomized differential comparisons and brute-force frontier enumeration: 1,000 of 1,000 each.
Maximum-bound 6,000 + 6,000 records and 40 cuts, repeated local reference timings: 0.1494 s, 0.1692 s, 0.1113 s. No stress timeout.

## Known limits and external risks

* Docker, the official toolchain, the exact Python 3.12 verifier image and exact pinned pytest/CTRF pair were not executable in this local environment. The pinned plugin's published distribution and `--ctrf` option were externally checked, not executed.
* AI authorship and similarity stages are external classifier/database judgments; our manual inspection is not an official pass.
* External 0/3 easiness and nonzero eight-run difficulty results do not exist for these bytes. The reference proves a solution exists, not that frontier agents can find it.
* Source restriction and root-owned sealed test data are exercised by the local root runner and declared in the Dockerfiles, but exact official container isolation is unverified.

The ZIP is an auditable candidate, not a claim that every external stage passed.
