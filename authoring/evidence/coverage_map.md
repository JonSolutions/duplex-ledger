# Public-contract coverage

| Public requirement | Independent verifier behavior | Hidden-case families |
| --- | --- | --- |
| CLI takes input/output paths | Executes collected `/app/duplex.py` using its command line in a private workdir | All 20 |
| Both lanes treated as ordered append-only records | Reverse scan reconstructs effective records and one-based positions | All 20 |
| Greatest mutually stable prefix pair per cut | Independent repeated direct fence scans; compares exact frontier | Base cascade plus extra generated fences |
| Cross-lane rollback cascades | Base motif contains alternating fence invalidations that require repeated reduction | All 20 |
| Input-order independent cuts and final-balances-last | Requests are shuffled and repeated; final balances checked against last result | All 20 |
| Highest generation globally, irrespective of append order | Base revision 2 followed by revision 1; randomized later generations | All 20 |
| Last record within selected generation | Duplicated puts, later puts, and repeated voids | Base duplicates and varied generated cases |
| Void supersedes one or both posted legs | Base one-sided void plus random voids | All 20 |
| Missing leg excludes transfer | Base reduced cuts plus asymmetric additions | All 20 |
| Payload mismatch excludes transaction | Base conflicting same-generation legs | All 20 |
| Matched legs move money exactly once | Exact integer replay with conservation check | All 20 |
| Negative balances accepted | Signed public and sealed initial balances | All 20 |
| Sorting, exact shapes, positions | Recursive exact result equality and strict JSON-type/shape assertions | All 20 |
| Repeated cuts independent; no hidden cached state | Shuffled/repeated cut pairs, including later then earlier cuts | All 20 |
| Bounds and scaling | Separate three-run 6,000+6,000-record, 40-cut reference stress | Local stress report, not a hidden grader result |

The checker does not import submitted code for expectations. Authoring goldens were produced by the independent direct-scan oracle, then recomputed by that oracle during each verifier run. The scorer checks the entire output, not just a claimed balance or process exit code.
