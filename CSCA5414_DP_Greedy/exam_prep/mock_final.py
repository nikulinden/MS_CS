"""
CSCA 5414 — mock final (practice, Sun Dec 6)
=============================================
Five problems, one or two per module, in the problem-set style.
Budget: about 2.5 hours. Same rules as the real exam: your own notes and the
Python docs only.

For each problem:
  1. On paper: what one cell / call means, base cases, recurrence or greedy
     rule, running time. (Ungraded, like the real exam's design part.)
  2. Replace the `raise NotImplementedError` with your code.
  3. Run this file:  python mock_final.py        (all problems)
                     python mock_final.py 3      (just problem 3)

The tests behave like the autograder: small hand cases, a brute-force
comparison on random tiny inputs, then one large input with a TIME LIMIT
(a correct but slow solution fails).

Solutions: mock_final_solutions.py. Don't open it until you've passed or
spent 30 minutes stuck on that problem.
"""

import heapq, random, sys, time, itertools


# ---------------------------------------------------------------------------
# Problem 1 (Module 1, divide and conquer) — suggested 25 min
# ---------------------------------------------------------------------------
def count_inversions(a):
    """
    An inversion is a pair of positions i < j with a[i] > a[j].
    Return the number of inversions in the list a.

        count_inversions([2, 4, 1, 3, 5]) -> 3    (pairs (2,1), (4,1), (4,3))
        count_inversions([5, 4, 3, 2, 1]) -> 10
        count_inversions([1, 1, 1])       -> 0    (equal values are not inversions)

    Large test: n = 200,000 within 3 seconds, so checking every pair (Θ(n²))
    will time out. Target: Θ(n log n).
    Hint, only if stuck: think about merge sort.
    """
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Problem 2 (Module 2, DP, 2-D table + recovery) — suggested 40 min
# ---------------------------------------------------------------------------
def edit_distance(s, t):
    """
    Turn string s into string t using three operations, each costing 1:
        ('insert', i, ch)  insert character ch before position i of s
        ('delete', i)      delete s[i]
        ('replace', i, ch) replace s[i] with ch
    Positions i always refer to the ORIGINAL string s (0-based).
    List the operations in increasing order of position i.

    Return (minimum number of operations, list of operations).

        edit_distance("kitten", "sitting")[0]  -> 3
        edit_distance("", "abc")[0]            -> 3
        edit_distance("sunday", "saturday")[0] -> 3

    The tests apply your list of operations to s and check that the result is t,
    so any optimal list is accepted.
    Large test: two strings of length 2,000 within 5 seconds.
    """
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Problem 3 (Module 2, DP, take/skip) — suggested 25 min
# ---------------------------------------------------------------------------
def best_non_adjacent(a):
    """
    Choose some positions of the list a so that no two chosen positions are
    next to each other, maximizing the sum of the chosen values.
    Choosing nothing is allowed (sum 0). Values can be negative.

    Return (best sum, sorted list of chosen positions).

        best_non_adjacent([2, 7, 9, 3, 1]) -> (12, [0, 2, 4])
        best_non_adjacent([-1, -2])        -> (0, [])
        best_non_adjacent([])              -> (0, [])

    Large test: n = 200,000 within 3 seconds (so no recursion: use a table).
    """
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Problem 4 (Module 3, greedy + heap) — suggested 30 min
# ---------------------------------------------------------------------------
def assign_rooms(meetings):
    """
    meetings is a list of (start, end) pairs. Two meetings in the same room
    must not overlap; touching is fine ((1, 3) and (3, 5) can share a room).

    Use as FEW rooms as possible. Rooms are numbered 0, 1, 2, ...
    Return (number of rooms, room) where room[k] is the room of meetings[k].

        assign_rooms([(0, 30), (5, 10), (15, 20)])[0] -> 2
        assign_rooms([(1, 3), (3, 5), (5, 7)])[0]     -> 1
        assign_rooms([])                              -> (0, [])

    Large test: 200,000 meetings within 3 seconds.
    Hint, only if stuck: process meetings by start time; keep the rooms in a
    min-heap keyed by when each one becomes free.
    """
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Problem 5 (Module 4, SAT encoding) — suggested 35 min
# ---------------------------------------------------------------------------
# A small SAT solver is provided (same format as Problem Set 4: variables
# 1..n, literal 3 = x3, -3 = not x3, a clause is a list of literals (OR),
# a formula is a list of clauses (AND)). You don't need to change it.

def _evaluate(clauses, assign):
    undecided = False
    for cl in clauses:
        clause_true = clause_open = False
        for lit in cl:
            if abs(lit) not in assign:
                clause_open = True
            elif assign[abs(lit)] == (lit > 0):
                clause_true = True
        if not clause_true:
            if not clause_open:
                return -1
            undecided = True
    return 0 if undecided else 1

def sat_solve(clauses, n, assign=None, j=1):
    """Returns (True, {var: bool}) or (False, None)."""
    if assign is None:
        assign = {}
    for val in (True, False):
        a = dict(assign)
        a[j] = val
        e = _evaluate(clauses, a)
        if e == 1:
            return True, a
        if e == 0 and j < n:
            ok, res = sat_solve(clauses, n, a, j + 1)
            if ok:
                return True, res
    return False, None


def is_queens(cols):
    """
    5a (certificate check, 10 min). cols[r] is the column of the queen in row r
    (rows and columns 0..n-1, n = len(cols)). Return True if no two queens
    share a column or a diagonal. (Rows can't clash: one queen per row.)

        is_queens([1, 3, 0, 2]) -> True
        is_queens([0, 1, 2, 3]) -> False   (all on one diagonal)
    """
    raise NotImplementedError


def queens_to_sat(n):
    """
    5b (encoding). Build the clauses that say "n queens on an n x n board,
    one per row, none attacking another".
    Use variable number  r * n + c + 1  for "there is a queen at row r, column c".

    Return a list of clauses. The tests solve them with sat_solve(clauses, n * n).
    Pattern to reuse from PS4: "at least one" = one clause listing all options;
    "not both" = one clause [-a, -b] per clashing pair.
    """
    raise NotImplementedError


def solve_queens(n):
    """
    5c (extract). Use queens_to_sat + sat_solve. Return cols (as in 5a), or
    None if there's no solution.

        solve_queens(4) -> e.g. [1, 3, 0, 2]
        solve_queens(3) -> None
    """
    raise NotImplementedError


# ===========================================================================
# Tests — don't edit below this line
# ===========================================================================
def _timed(f, limit, *args):
    t = time.time()
    f(*args)
    dt = time.time() - t
    assert dt < limit, "too slow: %.1fs (limit %ss)" % (dt, limit)
    return dt

def test1():
    assert count_inversions([2, 4, 1, 3, 5]) == 3
    assert count_inversions([5, 4, 3, 2, 1]) == 10
    assert count_inversions([1, 1, 1]) == 0
    assert count_inversions([]) == 0 and count_inversions([7]) == 0
    for _ in range(200):
        a = [random.randint(0, 10) for _ in range(random.randint(0, 30))]
        want = sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])
        assert count_inversions(a) == want, ("brute force disagrees", a, want)
    return _timed(count_inversions, 3, [random.randint(0, 10**9) for _ in range(200000)])

def _apply(s, ops):
    s = list(s)
    shift = 0
    last = -1
    for op in ops:
        assert op[1] >= last, "operations must be in increasing position order"
        last = op[1]
        if op[0] == 'replace':
            s[op[1] + shift] = op[2]
        elif op[0] == 'delete':
            del s[op[1] + shift]; shift -= 1
        elif op[0] == 'insert':
            s.insert(op[1] + shift, op[2]); shift += 1
        else:
            raise AssertionError("unknown operation " + str(op))
    return ''.join(s)

def test2():
    assert edit_distance("kitten", "sitting")[0] == 3
    assert edit_distance("", "abc")[0] == 3 and edit_distance("abc", "")[0] == 3
    assert edit_distance("sunday", "saturday")[0] == 3
    assert edit_distance("same", "same") == (0, [])
    for _ in range(300):
        s = ''.join(random.choice('ab') for _ in range(random.randint(0, 7)))
        t = ''.join(random.choice('ab') for _ in range(random.randint(0, 7)))
        d, ops = edit_distance(s, t)
        assert len(ops) == d, ("cost doesn't match the number of operations", s, t)
        assert _apply(s, ops) == t, ("operations don't turn s into t", s, t, ops)
    # optimal? compare with a simple recursive version on tiny inputs
    from functools import lru_cache
    for _ in range(200):
        s = ''.join(random.choice('abc') for _ in range(random.randint(0, 5)))
        t = ''.join(random.choice('abc') for _ in range(random.randint(0, 5)))
        @lru_cache(None)
        def ed(i, j):
            if i == len(s): return len(t) - j
            if j == len(t): return len(s) - i
            if s[i] == t[j]: return ed(i + 1, j + 1)
            return 1 + min(ed(i + 1, j + 1), ed(i + 1, j), ed(i, j + 1))
        assert edit_distance(s, t)[0] == ed(0, 0), ("not optimal", s, t)
    return _timed(edit_distance, 5, 'x' * 1000 + 'ab' * 500, 'ab' * 600 + 'y' * 800)

def test3():
    assert best_non_adjacent([2, 7, 9, 3, 1]) == (12, [0, 2, 4])
    assert best_non_adjacent([-1, -2]) == (0, [])
    assert best_non_adjacent([]) == (0, [])
    for _ in range(300):
        a = [random.randint(-5, 10) for _ in range(random.randint(0, 10))]
        best = 0
        for k in range(1, len(a) + 1):
            for idx in itertools.combinations(range(len(a)), k):
                if all(idx[i + 1] - idx[i] > 1 for i in range(len(idx) - 1)):
                    best = max(best, sum(a[i] for i in idx))
        v, p = best_non_adjacent(a)
        assert v == best, ("wrong best sum", a, best, v)
        assert sum(a[i] for i in p) == v, ("positions don't add up to the sum", a, p)
        assert all(p[i + 1] - p[i] > 1 for i in range(len(p) - 1)), ("adjacent or unsorted positions", a, p)
    return _timed(best_non_adjacent, 3, [random.randint(-100, 100) for _ in range(200000)])

def test4():
    assert assign_rooms([(0, 30), (5, 10), (15, 20)])[0] == 2
    assert assign_rooms([(1, 3), (3, 5), (5, 7)])[0] == 1
    assert assign_rooms([]) == (0, [])
    for _ in range(300):
        m = [(s, s + random.randint(1, 5)) for s in [random.randint(0, 15) for _ in range(random.randint(0, 12))]]
        k, room = assign_rooms(m)
        depth = max([sum(1 for s, e in m if s <= x < e) for x in range(25)] + [0])
        assert k == depth, ("not the fewest rooms", m, k, depth)
        assert len(room) == len(m) and all(0 <= r < k for r in room), ("bad room numbers", m, room)
        for a in range(len(m)):
            for b in range(a + 1, len(m)):
                if room[a] == room[b]:
                    assert m[a][1] <= m[b][0] or m[b][1] <= m[a][0], ("overlap in one room", m[a], m[b])
    big = [(s, s + random.randint(1, 1000)) for s in [random.randint(0, 10**6) for _ in range(200000)]]
    return _timed(assign_rooms, 3, big)

def test5():
    assert is_queens([1, 3, 0, 2]) is True
    assert is_queens([0, 1, 2, 3]) is False
    assert is_queens([0, 2, 0, 2]) is False
    assert is_queens([0]) is True
    for n in range(1, 7):
        for cols in itertools.permutations(range(n)):
            ok = all(abs(cols[i] - cols[j]) != j - i for i in range(n) for j in range(i + 1, n))
            assert is_queens(list(cols)) == ok, ("is_queens wrong", cols)
    for n in [1, 2, 3, 4, 5, 6]:
        clauses = queens_to_sat(n)
        assert all(1 <= abs(l) <= n * n for cl in clauses for l in cl), "variable out of range 1..n*n"
        res = solve_queens(n)
        if n in (2, 3):
            assert res is None, ("n = %d has no solution" % n, res)
        else:
            assert res is not None and len(res) == n and is_queens(res), ("bad solution", n, res)
    return _timed(solve_queens, 10, 7)

if __name__ == '__main__':
    random.seed(5414)
    tests = [test1, test2, test3, test4, test5]
    pick = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]
    for k in pick:
        try:
            dt = tests[k - 1]()
            print("Problem %d: PASS  (large input %.2fs)" % (k, dt))
        except NotImplementedError:
            print("Problem %d: not started" % k)
        except AssertionError as e:
            print("Problem %d: FAIL  %s" % (k, e))
        except Exception as e:
            print("Problem %d: ERROR %s: %s" % (k, type(e).__name__, e))
