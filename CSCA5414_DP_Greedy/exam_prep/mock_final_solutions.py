"""
Solutions to mock_final.py, with the design notes the real exam asks for.
Run:  python mock_final_solutions.py   (keep it next to mock_final.py)
"""
import heapq


# Problem 1 — count inversions
# Design: merge sort that also counts. When an element from the RIGHT half
# is placed before the remaining LEFT elements, it forms an inversion with
# every one of them: add len(left) - i.
# T(n) = 2T(n/2) + Θ(n) = Θ(n log n)  (master method, case 2).
def count_inversions(a):
    def sort_count(lst):
        if len(lst) <= 1:
            return lst, 0
        mid = len(lst) // 2
        left, x = sort_count(lst[:mid])
        right, y = sort_count(lst[mid:])
        merged = []
        i = j = 0
        cross = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:          # <= : equal values are NOT inversions
                merged.append(left[i]); i += 1
            else:
                merged.append(right[j]); j += 1
                cross += len(left) - i       # all remaining left ones are bigger
        merged += left[i:] + right[j:]
        return merged, x + y + cross
    return sort_count(list(a))[1]


# Problem 2 — edit distance
# Cell: T[i][j] = fewest operations to turn s[i:] into t[j:].
# Base: T[m][j] = n - j (insert the rest of t); T[i][n] = m - i (delete the rest of s).
# Recurrence: equal letters -> T[i+1][j+1]; else 1 + min(replace T[i+1][j+1],
#             delete T[i+1][j], insert T[i][j+1]).
# Fill i from m down, j from n down. Θ(m·n) cells, Θ(1) each.
# Recovery: from (0, 0), redo the comparison and follow whichever move matches.
def edit_distance(s, t):
    m, n = len(s), len(t)
    T = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        T[i][n] = m - i
    for j in range(n + 1):
        T[m][j] = n - j
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if s[i] == t[j]:
                T[i][j] = T[i + 1][j + 1]
            else:
                T[i][j] = 1 + min(T[i + 1][j + 1], T[i + 1][j], T[i][j + 1])
    ops = []
    i = j = 0
    while i < m or j < n:
        if i < m and j < n and s[i] == t[j]:
            i += 1; j += 1
        elif i < m and j < n and T[i][j] == 1 + T[i + 1][j + 1]:
            ops.append(('replace', i, t[j])); i += 1; j += 1
        elif i < m and T[i][j] == 1 + T[i + 1][j]:
            ops.append(('delete', i)); i += 1
        else:
            ops.append(('insert', i, t[j])); j += 1
    return T[0][0], ops


# Problem 3 — best sum, no two neighbours
# Cell: T[i] = best sum using positions i, i+1, ...   (T[n] = T[n+1] = 0)
# Recurrence: T[i] = max(skip T[i+1], take a[i] + T[i+2]).
# Fill i from n-1 down to 0: Θ(n). Two extra cells avoid an index check.
# Recovery: walk i = 0.., take i when that's what produced T[i]
# (the a[i] > 0 check skips useless zeros/negatives).
def best_non_adjacent(a):
    n = len(a)
    T = [0] * (n + 2)
    for i in range(n - 1, -1, -1):
        T[i] = max(T[i + 1], a[i] + T[i + 2])
    picked = []
    i = 0
    while i < n:
        if a[i] > 0 and a[i] + T[i + 2] == T[i]:
            picked.append(i); i += 2         # took i: next one can't be used
        else:
            i += 1
    return T[0], picked


# Problem 4 — fewest meeting rooms
# Greedy: go through meetings by START time. Reuse the room that frees up
# earliest if it's free by now; otherwise open a new room.
# Why optimal: a new room is opened only when every open room is busy at
# time s, so that many meetings overlap at s; no schedule can use fewer.
# Θ(n log n): the sort + one push/pop per meeting.
def assign_rooms(meetings):
    order = sorted(range(len(meetings)), key=lambda k: meetings[k][0])
    free_at = []                             # min-heap of (end time, room)
    room = [0] * len(meetings)
    rooms = 0
    for k in order:
        s, e = meetings[k]
        if free_at and free_at[0][0] <= s:   # <= : touching is fine
            _, r = heapq.heappop(free_at)
        else:
            r = rooms
            rooms += 1
        room[k] = r
        heapq.heappush(free_at, (e, r))
    return rooms, room


# Problem 5 — n queens via SAT
# 5a: certificate check, Θ(n²) pairs.
def is_queens(cols):
    n = len(cols)
    for i in range(n):
        for j in range(i + 1, n):
            if cols[i] == cols[j] or abs(cols[i] - cols[j]) == j - i:
                return False
    return True

# 5b: variable r*n + c + 1. "At least one per row" + "not both" for every
# clashing pair (same row, column, or diagonal). Same pattern as 3-coloring.
# Size: n clauses + O(n^4) pairs checked -> polynomial, as a reduction must be.
def q(r, c, n):
    return r * n + c + 1

def queens_to_sat(n):
    clauses = []
    for r in range(n):
        clauses.append([q(r, c, n) for c in range(n)])
    cells = [(r, c) for r in range(n) for c in range(n)]
    for a in range(len(cells)):
        for b in range(a + 1, len(cells)):
            r1, c1 = cells[a]
            r2, c2 = cells[b]
            if r1 == r2 or c1 == c2 or abs(r1 - r2) == abs(c1 - c2):
                clauses.append([-q(r1, c1, n), -q(r2, c2, n)])
    return clauses

# 5c: extract. Each row has exactly one True variable; its column is the answer.
def solve_queens(n):
    import mock_final
    ok, a = mock_final.sat_solve(queens_to_sat(n), n * n)
    if not ok:
        return None
    return [c for r in range(n) for c in range(n) if a.get(q(r, c, n))]


if __name__ == '__main__':
    import mock_final, random
    for name in ['count_inversions', 'edit_distance', 'best_non_adjacent',
                 'assign_rooms', 'is_queens', 'queens_to_sat', 'solve_queens']:
        setattr(mock_final, name, globals()[name])
    random.seed(5414)
    for k, test in enumerate([mock_final.test1, mock_final.test2, mock_final.test3,
                              mock_final.test4, mock_final.test5], 1):
        print("Problem %d: PASS  (large input %.2fs)" % (k, test()))
