# Quality criterion-by-criterion audit

Status definitions: **local** = executed and/or mechanically checked; **inspection** = directly reviewed, not externally certified; **partial** = known local evidence but official/external gate remains.

| # | Criterion | Evidence | Status |
| --- | --- | --- | --- |
| 1 | No extraneous files | Structural manifest scanner rejects cache, logs, backup versions and generated output in release ZIP. | local |
| 2 | Agentic task quality | Starter and executable replay contract require source inspection, differential testing and a persistent repair. | inspection |
| 3 | Anti-cheat robustness | Five concrete malicious replacements scored 0; unprivileged replay and root-only grading data. | local |
| 4 | Binary reward | Verifier writes exactly 0 on startup and 1 only on all-test success. Three nop and three oracle repeats checked. | local |
| 5 | Category and tags | Software; Systems and Algorithms; journal durability, revisions and recovery. | inspection |
| 6 | CTRF reporting | Shipped entrypoint writes CTRF via pinned 0.5.2 plugin; local option shim produced CTRF with 20 test records. Pin not run locally. | partial |
| 7 | Deterministic reproducibility | Fixed generator seeds, deterministic cuts and exact integer comparison; repeated oracle rewards stable. | local |
| 8 | Difficulty | Three modeled partial fixes failed while passing public example. No hosted pass-rate measurement. | partial |
| 9 | Difficulty explanation quality | Metadata names mutual prefix closure and out-of-order revision authority, with concrete failure paths. | inspection |
| 10 | Do-not-modify enforcement | Only the single Python executable artifact is collected; verifier owns independent data. | inspection |
| 11 | Environment hygiene | No solution or test content copied by agent Dockerfile; scanner excludes caches and local outputs. | local |
| 12 | Essential difficulty | Two naturally coupled correctness invariants; max test size not the source of difficulty. | inspection |
| 13 | Functional verification | Full 20-case independent golden comparison plus 1,000 brute-frontier differential cases. | local |
| 14 | Instruction concision | Public instruction contains short operational goal and points to complete public SPEC; exact suffix. | inspection |
| 15 | Interesting technical content | Two-lane crash recovery with generation supersession and partial durability fences. | inspection |
| 16 | Novelty | Visible prior-family and limited public conceptual comparison documented; private corpus inaccessible. | partial |
| 17 | Outcome verification | Exact frontier, withheld reason, matching leg positions, balances and final-result checks. | local |
| 18 | Separate verifier configuration | task.toml declares environment_mode separate and has dedicated tests/Dockerfile. | inspection |
| 19 | Solution explanation quality | Metadata gives prefix-maximum fixed-point method followed by generation-keyed effective-record selection. | inspection |
| 20 | Solution quality | Reference matched independent oracle on 20 sealed and 1,000 randomized small cases. | local |
| 21 | Solvability | General self-contained reference exists and passes. Actual agent solvability is externally unmeasured. | partial |
| 22 | Structured data schema | SPEC gives every input and output field, ordering, bounds, precedence and signed integer semantics. | inspection |
| 23 | Task name | Organization prefix appears exactly once: task.toml task.name. | local |
| 24 | Task security | Child process drops to uid 10001, runs with isolated Python path and root-owned sealed tests. | local |
| 25 | task.toml schema | tomllib parses v1.4 metadata, artifacts, resource and timeout declarations; official validator unavailable. | partial |
| 26 | Test-instruction alignment | Coverage map ties every scored rule to public SPEC. | inspection |
| 27 | Typos | Manual editorial and JSON/TOML/Python/shell syntax review. | inspection |
| 28 | Verifiability | Verifier independently replays and checks exact entire recovery result; no subjective grading. | local |
| 29 | Verification explanation quality | Metadata matches the implemented oracle, exact matching and child-process isolation. | inspection |
| 30 | Verifier execution isolation | Local root runner successfully invoked uid 10001 subprocess; Docker image separation not run. | partial |
| 31 | Artifact efficiency | Only /app/duplex.py is collected, with standard-library dependencies only. | inspection |
| 32 | Expert time estimate | 9 hours expert estimate vs 3 hours agent budget. Subjective estimate, not a measurement. | inspection |
| 33 | Resource configuration | 2 CPUs, 4,096 MB memory, 10,240 MB storage, GPU0, 900s verifier; Docker run not available. | partial |
| 34 | Reviewability | Deterministic generator, human-readable SPEC, separate reference and independent checker, coverage and test evidence. | inspection |

All 34 criteria are listed individually. No local review substitutes for the hosted quality stage.
