# Duplex journal recovery contract

The program takes two command-line arguments, an input JSON file and an output JSON file. It writes one JSON object with exactly the shape below. All integers are mathematical integers, not floats. Inputs are valid under the bounds below. Do not modify the input file.

## Input

`accounts` is an object mapping 1 to 24 distinct nonempty ASCII account names to starting integer balances. Starting balances may be negative. `lanes` is an object with exactly `left` and `right`, each an ordered list of up to 6,000 records. A list position is one-based when reported or mentioned in the contract. `cuts` is a nonempty list of at most 40 pairs `[l, r]`, each bounded by the corresponding lane length. Cuts are independent recovery requests. Process them in input order and include a result for each, including repeated cuts.

Each lane record has exactly one of these shapes:

* `{"kind":"fence","need":n}`: the record in this lane asserts that the opposite lane must include at least its first `n` records before this fence can be included. `need` may be zero or as large as the full opposite lane length. A fence does not itself post or void a transfer.
* `{"kind":"put","id":s,"gen":g,"from":a,"to":b,"amount":v}`: an assertion for a transfer revision. `id` is a nonempty ASCII transaction name. `gen` is a nonnegative integer. `from` and `to` name distinct accounts. `amount` is a positive integer. Both lanes use the same record shape for a put. A put in only one lane is not enough to settle it.
* `{"kind":"void","id":s,"gen":g}`: a withdrawal of an assertion for exactly this transaction name and generation. It is legal to void a revision not previously seen on that lane. Repeated puts and voids are legal, including older generations arriving after newer generations. There are no other operation types.

At most 1,500 distinct `(id, gen)` pairs occur in a full input. Names compare by ordinary ASCII code-point order. The input does not contain expected answers, grading hints, or hidden fields.

## Durable prefix repair

For each requested cut `[l, r]`, retain only journal prefixes of lengths `L <= l` and `R <= r`. A pair is *stable* when every left fence in its first `L` records has `need <= R`, and every right fence in its first `R` records has `need <= L`. Choose the componentwise greatest stable pair within the requested cut. This pair always exists, as `[0, 0]` is stable. In particular, do not choose an arbitrary stable pair, and do not silently skip an offending fence while retaining later entries from its lane. If removing a suffix on one lane makes a fence on the other lane unsatisfied, continue repairing until the pair is stable.

The greatest pair is unique. Increasing the requested cut never decreases either repaired prefix, though the set of settled transfers can still change when later revisions arrive.

## Transfer visibility inside the stable pair

Look only at the first `L` left records and first `R` right records. Ignore fences while determining transfer state. For each transaction name `id` appearing in a put or void on either prefix, find the **greatest generation number** appearing for that name anywhere in those two prefixes. Lower generations are suppressed, regardless of when their records arrived. They do not revive if the newest generation has only one surviving leg or is void.

For each lane, consider only that name and this greatest generation. The *lane's effective record* is the **last** put or void for this `(id, gen)` in that lane's accepted prefix. It may be absent. A later record for an older generation does not replace it. Position means the one-based position of that effective record.

Classify this greatest generation using this exact precedence:

1. If either effective record is a void, reason is `"void"`.
2. Otherwise, if either effective record is absent, reason is `"unpaired"`.
3. Otherwise both effective records are puts. If `from`, `to`, or `amount` differs, reason is `"conflict"`.
4. Otherwise the transaction is committed once, with the common payload. The two effective put positions identify its accepted legs, including when either leg is a duplicate put.

A committed transfer subtracts its amount once from `from` and adds it once to `to`. Do not reject a transfer for overdraft. Both lanes describe the same transfer; do not apply it twice. Transactions commute for the purpose of the final balances. Withheld transactions have no balance effect. Voids never themselves move money.

## Output

Return a single object with exactly keys `snapshots` and `final_balances`. `snapshots` contains one object per requested cut, in input order. Each snapshot has exactly these keys:

```
{
  "cut": [0, 0],
  "frontier": [0, 0],
  "committed": [
    {"id":"t", "gen":0, "from":"a", "to":"b", "amount":7, "positions":[1,2]}
  ],
  "withheld": [
    {"id":"other", "gen":1, "reason":"unpaired"}
  ],
  "balances": {"a":0, "b":0}
}
```

`cut` repeats the requested pair. `frontier` is the repaired stable pair. `committed` and `withheld` are separately sorted by `id` using ASCII ordering, with each transaction name appearing in exactly one of these arrays at its greatest visible generation. `positions` contains the one-based positions of the effective puts in left/right order. `balances` contains exactly all input account names and their resulting integer amounts, even zero-balance accounts. `final_balances` equals `balances` from the **last snapshot**, not the largest cut in any ordering. No fields may be omitted or added.

The public example is a shape check, not a complete validation dataset. Every tested rule above is part of this contract. The intended running environment is offline Python 3.12; additional packages are not installed for replay.
