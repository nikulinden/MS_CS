def lssLength(a, i, j):
    n = len(a)
    if 0 <= j < n:
        aj = a[j]
    else:
        aj = None
    # aj = a[j] if 0 <= j < len(a) else None
    if i == n:
        return 0
    if aj is not None and abs(a[i] - aj) > 1:
        return lssLength(a, i+1, aj)
    return max (lssLength(a, i+1, a[i]) + 1, lssLength(a, i + 1, aj))

print('--Test1--')
n1 = lssLength([1, 4, 2, -2, 0, -1, 2, 3],0, -1)
print(n1)
assert n1== 4, f'Test 1 failed: expected answer 4, your code: {n1}'
print('passed')
    