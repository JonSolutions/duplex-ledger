"""Reference for the public duplex-recovery contract. Collected artifact is one file."""
import bisect
import json
import sys


def prefix_requirements(log):
    maxima = [0]
    for record in log:
        maxima.append(max(maxima[-1], record['need']) if record['kind'] == 'fence' else maxima[-1])
    return maxima


def stable_cut(a, b, req_a, req_b):
    # Each reduction removes an offending fence and its following suffix.
    while True:
        na = bisect.bisect_right(req_a, b, 0, a + 1) - 1
        nb = bisect.bisect_right(req_b, na, 0, b + 1) - 1
        if (na, nb) == (a, b):
            return [a, b]
        a, b = na, nb


def states_at(left, right, frontier):
    latest = [{}, {}]
    maximum = {}
    for side, (stream, length) in enumerate(zip((left, right), frontier)):
        for position, item in enumerate(stream[:length], 1):
            if item['kind'] == 'fence':
                continue
            key = (item['id'], item['gen'])
            latest[side][key] = (item, position)
            maximum[item['id']] = max(maximum.get(item['id'], -1), item['gen'])
    return latest, maximum


def snapshot(problem, cut, req_a, req_b):
    a, b = problem['lanes']['left'], problem['lanes']['right']
    frontier = stable_cut(*cut, req_a, req_b)
    latest, maximum = states_at(a, b, frontier)
    balances = dict(problem['accounts'])
    committed, withheld = [], []
    for name in sorted(maximum):
        gen = maximum[name]
        key = (name, gen)
        left = latest[0].get(key)
        right = latest[1].get(key)
        records = (left, right)
        if any(rec is not None and rec[0]['kind'] == 'void' for rec in records):
            reason = 'void'
        elif left is None or right is None:
            reason = 'unpaired'
        else:
            l, r = left[0], right[0]
            if (l['from'], l['to'], l['amount']) != (r['from'], r['to'], r['amount']):
                reason = 'conflict'
            else:
                balances[l['from']] -= l['amount']
                balances[l['to']] += l['amount']
                committed.append({'id': name, 'gen': gen, 'from': l['from'], 'to': l['to'],
                                  'amount': l['amount'], 'positions': [left[1], right[1]]})
                continue
        withheld.append({'id': name, 'gen': gen, 'reason': reason})
    return {'cut': list(cut), 'frontier': frontier, 'committed': committed,
            'withheld': withheld, 'balances': balances}


def recover(problem):
    req_a = prefix_requirements(problem['lanes']['left'])
    req_b = prefix_requirements(problem['lanes']['right'])
    results = [snapshot(problem, cut, req_a, req_b) for cut in problem['cuts']]
    return {'snapshots': results, 'final_balances': dict(results[-1]['balances'])}


def main():
    with open(sys.argv[1], encoding='utf-8') as f:
        problem = json.load(f)
    result = recover(problem)
    with open(sys.argv[2], 'w', encoding='utf-8') as f:
        json.dump(result, f, separators=(',', ':'), sort_keys=True)


if __name__ == '__main__':
    main()
