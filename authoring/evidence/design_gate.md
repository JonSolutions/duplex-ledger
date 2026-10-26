# Design gate and calibration model

Problem: repair two mutually fenced append-only settlement lanes while preserving revision-level transaction identity. These lanes record two independent assertions of the same economic transfer. The business requirement is to materialize only jointly accepted latest revisions at each durability cut.

Central invariant A: recovered lane prefixes must be the unique componentwise greatest pair that satisfies every cross-lane fence inside each accepted prefix. Rolling back one lane can invalidate a previously satisfied fence on the other lane. Prefix repair must reach a fixed point without skipping individual records inside a prefix.

Central invariant B: after frontier repair, the greatest generation per transaction is global across both lanes, whereas the effective record within that generation is the last physical record per lane. The highest generation suppresses older generations even before its two legs agree. Within this generation, void, missing leg, and mismatched payload have distinct precedence and effects.

The two invariants interact because shrinking a prefix changes which revision is globally greatest, which in turn changes accepted positions and balances. A larger requested cut can reveal a new generation that temporarily removes a previously settled transfer. This behavior is stated publicly in the spec.

Three modeled shallow approaches and local evidence:

| Plausible initial approach | Why the public example passes | Actual local hidden-case result | Reasoning gap |
| --- | --- | --- | --- |
| Repair each lane once based on the other lane's initial or partly reduced cut | Public example has no fences | Reward 0, first sealed case fails | Mutual fence closure requires repeated bilateral suffix removal |
| Fix mutual fences, then use latest physical arrival for revision identity | Public example has ordered revisions | Reward 0, first sealed case fails | Generation order and physical append order are independent |
| Compute revisions and frontiers but trust one lane's payload when the other disagrees | Public example has no conflicting puts | Reward 0, first sealed case fails | Jointly matching payload is required to materialize exactly once |

These are **three deliberately incomplete implementations**, not three hosted agent trials. All three were directly executed through the package's shipped verifier entrypoint and accepted on the public example, then rejected on the first sealed case. Their failures provide evidence of discriminating local coverage, not a measured easiness score.

Expert route: inspect the existing reducer; make small conflicting and interdependent-fence examples; derive a monotone shrinking fixed-point over prefix counts; index latest records by `(id, generation)` while retaining the greatest generation per transaction name; use the exact published precedence to materialize and audit settled transfers. Compare against independent reverse-scan reference examples. Performance is not the obstacle: the reference processes 6,000 records on each lane and 40 cuts in 0.1113–0.1692 seconds locally across three trials, substantially below the 60-second per-input cap.

The target for the external low-budget probe is 0/3 solves. The accepted full-budget window is nonzero and below 7/8; calibration aims for 1–3/8. These are targets only. No hosted agent attempts or trajectories were available. The expert algorithm and independent 1,000-case differential test demonstrate solvability of the specified problem, but not the eventual frontier-agent pass rate.
