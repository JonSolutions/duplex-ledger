# Duplex ledger repair

A code-repair task in Software / Systems + Algorithms. The learner sees `environment/app/`, `instruction.md`, and the public example. The reference and sealed checker are deliberately separate.

The package contains a broken starter reducer, the full public specification, a self-contained reference, independent verifier logic, deterministic sealed cases and goldens, a package audit, and release evidence. Run `solution/solve.sh` in the authoring image before a local reference check. Run `tests/test.sh` in a verifier image with the collected `/app/duplex.py` mounted read-only. Official external probe results are not included or implied.
