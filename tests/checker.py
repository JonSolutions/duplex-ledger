"""Independent verifier. The submitted implementation is never imported."""
import ctypes
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile

UID = 10001
GID = 10001
SOLVER = Path('/app/duplex.py')


def privilege_drop():
    os.setsid()
    libc = ctypes.CDLL(None)
    libc.prctl(38, 1, 0, 0, 0)  # no-new-privs
    os.setgroups([])
    os.setgid(GID)
    os.setuid(UID)


def stop_children():
    for path in Path('/proc').iterdir():
        if not path.name.isdigit():
            continue
        try:
            if path.stat().st_uid == UID and int(path.name) != os.getpid():
                os.kill(int(path.name), signal.SIGKILL)
        except (FileNotFoundError, PermissionError, ProcessLookupError):
            pass


def execute(case, timeout=60):
    assert SOLVER.is_file(), 'collected artifact missing'
    os.chmod(SOLVER, 0o555)
    run = Path(tempfile.mkdtemp(prefix='duplex_replay_'))
    try:
        inp = run / 'input.json'
        out = run / 'output.json'
        shutil.copyfile(case, inp)
        os.chown(run, UID, GID)
        os.chmod(run, 0o700)
        os.chown(inp, UID, GID)
        os.chmod(inp, 0o400)
        env = {'PATH':'/usr/local/bin:/usr/bin:/bin','PYTHONPATH':'','HOME':str(run),
               'TMPDIR':str(run),'PYTHONDONTWRITEBYTECODE':'1'}
        proc = subprocess.Popen([sys.executable, '-I', str(SOLVER), str(inp), str(out)],
                                cwd=run, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, preexec_fn=privilege_drop)
        try:
            stdout, stderr = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            try: os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError: pass
            proc.communicate()
            raise AssertionError('solver subprocess timeout')
        finally:
            stop_children()
        assert proc.returncode == 0, f'nonzero exit {proc.returncode}: {stderr[-1200:]}'
        assert out.is_file(), 'output not written'
        assert out.stat().st_size <= 8_000_000, 'output exceeds size limit'
        with out.open(encoding='utf-8') as f:
            value = json.load(f)
        return value
    finally:
        stop_children()
        shutil.rmtree(run, ignore_errors=True)


def independent_frontier(lane_a, lane_b, cut):
    # Simpler independent monotone-pruning implementation. It enumerates all
    # included fence constraints after each shrink, without prefix maxima.
    a, b = cut
    while True:
        new_a = a
        for i in range(a):
            item = lane_a[i]
            if item['kind'] == 'fence' and item['need'] > b:
                new_a = i
                break
        new_b = b
        for i in range(b):
            item = lane_b[i]
            if item['kind'] == 'fence' and item['need'] > new_a:
                new_b = i
                break
        if (new_a, new_b) == (a, b):
            return [a, b]
        a, b = new_a, new_b


def independent_snapshot(problem, cut):
    a, b = problem['lanes']['left'], problem['lanes']['right']
    frontier = independent_frontier(a, b, cut)
    # Collect names first, then use independent reverse walks to find last
    # record of the maximum generation for each name and each lane.
    prefixes = (a[:frontier[0]], b[:frontier[1]])
    generations = {}
    for records in prefixes:
        for row in records:
            if row['kind'] != 'fence':
                name, gen = row['id'], row['gen']
                if name not in generations or gen > generations[name]:
                    generations[name] = gen
    committed, withheld = [], []
    balances = dict(problem['accounts'])
    for name in sorted(generations):
        gen = generations[name]
        effective = []
        for records in prefixes:
            match = None
            for pos in range(len(records) - 1, -1, -1):
                row = records[pos]
                if row['kind'] != 'fence' and row['id'] == name and row['gen'] == gen:
                    match = (row, pos + 1)
                    break
            effective.append(match)
        left, right = effective
        if any(x is not None and x[0]['kind'] == 'void' for x in effective):
            reason = 'void'
        elif left is None or right is None:
            reason = 'unpaired'
        elif any(left[0][field] != right[0][field] for field in ('from', 'to', 'amount')):
            reason = 'conflict'
        else:
            row = left[0]
            balances[row['from']] -= row['amount']
            balances[row['to']] += row['amount']
            committed.append({'id': name, 'gen': gen, 'from': row['from'],
                              'to': row['to'], 'amount': row['amount'],
                              'positions': [left[1], right[1]]})
            continue
        withheld.append({'id':name, 'gen':gen, 'reason':reason})
    assert sum(balances.values()) == sum(problem['accounts'].values())
    assert len(committed) + len(withheld) == len(generations)
    return {'cut':list(cut), 'frontier':frontier, 'committed':committed,
            'withheld':withheld, 'balances':balances}


def expected(problem):
    rows = [independent_snapshot(problem, cut) for cut in problem['cuts']]
    return {'snapshots':rows, 'final_balances':rows[-1]['balances']}


def check_shape(answer, problem):
    assert isinstance(answer,dict) and set(answer)=={'snapshots','final_balances'}
    assert type(answer['snapshots']) is list and len(answer['snapshots'])==len(problem['cuts'])
    assert type(answer['final_balances']) is dict
    assert set(answer['final_balances']) == set(problem['accounts'])
    for snap, cut in zip(answer['snapshots'], problem['cuts']):
        assert type(snap) is dict and set(snap)=={'cut','frontier','committed','withheld','balances'}
        assert snap['cut']==cut and type(snap['frontier']) is list and len(snap['frontier'])==2
        assert type(snap['committed']) is list and type(snap['withheld']) is list
        assert type(snap['balances']) is dict and set(snap['balances'])==set(problem['accounts'])
        assert all(type(v) is int for v in snap['balances'].values())
        assert sum(snap['balances'].values())==sum(problem['accounts'].values())
        for row in snap['committed']:
            assert type(row) is dict and set(row)=={'id','gen','from','to','amount','positions'}
            assert type(row['gen']) is int and type(row['amount']) is int
            assert type(row['positions']) is list and len(row['positions'])==2
            assert all(type(n) is int for n in row['positions'])
        for row in snap['withheld']:
            assert type(row) is dict and set(row)=={'id','gen','reason'}
            assert row['reason'] in ('void','unpaired','conflict') and type(row['gen']) is int
    assert answer['final_balances'] == answer['snapshots'][-1]['balances']


def verify(case_path, golden_path):
    problem = json.loads(Path(case_path).read_text())
    golden = json.loads(Path(golden_path).read_text())
    predicted = expected(problem)
    assert golden == predicted, 'sealed golden and independent verifier disagree'
    received = execute(case_path)
    check_shape(received, problem)
    assert received == golden, 'incorrect recovery snapshot or balance'
