"""Recovery reducer used by the settlement replay command."""
import json
import sys


def repair_prefix(left, right, limit):
    l, r = limit
    # A fence that has no durable peer record marks the end of the lane.
    for i, rec in enumerate(left[:l]):
        if rec['kind'] == 'fence' and rec['need'] > r:
            l = i
            break
    for j, rec in enumerate(right[:r]):
        if rec['kind'] == 'fence' and rec['need'] > l:
            r = j
            break
    return l, r


def current(left, right, frontier):
    last = [{}, {}]
    for lane, prefix in enumerate((left[:frontier[0]], right[:frontier[1]])):
        for pos, rec in enumerate(prefix, 1):
            if rec['kind'] != 'fence':
                last[lane][rec['id']] = (rec, pos)
    return last


def recover(problem):
    left = problem['lanes']['left']
    right = problem['lanes']['right']
    answers = []
    for cut in problem['cuts']:
        frontier = repair_prefix(left, right, cut)
        state = current(left, right, frontier)
        balances = problem['accounts'].copy()
        committed, withheld = [], []
        for name in sorted(set(state[0]) | set(state[1])):
            a = state[0].get(name)
            b = state[1].get(name)
            gen = max(x[0]['gen'] for x in (a, b) if x is not None)
            if any(x and x[0]['kind'] == 'void' for x in (a, b)):
                withheld.append({'id': name, 'gen': gen, 'reason': 'void'})
            elif a is None or b is None:
                withheld.append({'id': name, 'gen': gen, 'reason': 'unpaired'})
            else:
                rec = a[0]
                balances[rec['from']] -= rec['amount']
                balances[rec['to']] += rec['amount']
                committed.append({'id': name, 'gen': gen, 'from': rec['from'], 'to': rec['to'],
                                  'amount': rec['amount'], 'positions': [a[1], b[1]]})
        answers.append({'cut': cut, 'frontier': list(frontier), 'committed': committed,
                        'withheld': withheld, 'balances': balances})
    return {'snapshots': answers, 'final_balances': answers[-1]['balances']}


def main():
    with open(sys.argv[1], encoding='utf-8') as f:
        problem = json.load(f)
    result = recover(problem)
    with open(sys.argv[2], 'w', encoding='utf-8') as f:
        json.dump(result, f, separators=(',', ':'), sort_keys=True)


if __name__ == '__main__':
    main()
