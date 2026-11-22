def lcs(s1, s2, i, j):
    assert 0 <= i and i <= len(s1)
    assert 0 <= j and j <= len(s2)
    if i == len(s1):
        return 0
    if j == len(s2):
        return 0
    if s1[i] == s2[j]:
        return 1 + lcs(s1, s2, i, j)
    else:
        return max(lcs(s1, s2, i+1, j), lcs(s1, s2, i, j+1))

def memoize_lcs(s1, s2):
    m = len(s1)
    n = len(s2)
    # creare 2D memo table with 0s and empty solution 2D grid 
    memo_table = [ [0 for j in range(n+1)] for i in range(m+1)]
    solution_info = [ ['' for j in range(n+1)] for i in range(m+1)]

    for i in range(m-1, -1, -1):
        for j in range(n-1, -1, -1):
            if s1[i] == s2[j]:
                memo_table[i][j] = memo_table[i+1][j+1] + 1
                solution_info[i][j] = 'match'
            else:
                memo_table[i][j], solution_info[i][j] = max((memo_table[i+1][j], 'right'), (memo_table[i][j+1], 'down'))
    # recover the solution, lcs
    lcs = ''
    match_locations = []
    i, j = 0, 0
    while (i < m and j < n):
        if solution_info[i][j] == 'match':
            assert s1[i] == s2[j]
            lcs = lcs + s1[i]
            match_locations.append((i,j))
            i, j = i + 1, j + 1
        elif solution_info[i][j] == 'right':
            i, j = i+1, j
        else:
            assert solution_info[i][j] == 'down'
            i, j = i, j + 1
    
    return lcs, match_locations

s1 = "GATTACA"
s2 = "ACTGATAACAA"
(lcs, match_locations) = memoize_lcs(s1, s2)
print(f'Longest common subsequence: {lcs} length= {len(lcs)}')
print('Matches:')
print('\t Char:\t i, j')
for (i, j) in match_locations:
    print(f'\t {s1[i]}:\t {i}, {j}')