The two journal lanes of the settlement service sometimes disagree after a crash. Its recovery command runs, but it can expose a transfer that is not jointly durable, or restore a superseded transfer while repairing the lane cursors. Repair `/app/duplex.py` so the recovered snapshots follow `/app/SPEC.md` exactly.

Keep the command line `python3 /app/duplex.py INPUT.json OUTPUT.json`. Only `/app/duplex.py` is collected and replayed. Put all submitted solution logic in that one file. Do not rely on copies of the public example or on other files you create during the agent run.

The supplied input is `/app/data/example.json`. Before finishing, run your repaired program on it and write `/app/output/example_recovered.json`. The verifier replays the collected file on additional valid cases, including different durability cuts, interdependent lane fences, revisions arriving out of generation order, repeated records, one-sided voids, and conflicting transfer legs. Recovered balances are integer amounts. There is no overdraft rule.

Read the spec closely before changing the reducer. In particular, a stable pair of journal prefixes and an agreed transfer generation are different questions. A plausible result for one cut may be wrong at a later cut even if the available records have only grown.

The replay image uses Python 3.12 with the standard library only. Each sealed invocation has a 60-second limit. The verifier executes the submitted program without network access and requires the exact JSON shape and ordering described in the spec.

You have 10800 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
