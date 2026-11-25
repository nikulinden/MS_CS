#      a0  a1 a2 a3 a4 a5 a6 a7  a8  a9  a10 a11
s = [0,  1, 3, 0, 5, 3, 5, 6,  8,  8,  2,  12]   # start times
f = [0,  4, 5, 6, 7, 9, 9, 10, 11, 12, 14, 16]   # finish times (already sorted)


def greedy_select(s, f):
    ''' Iterative version. Running time Θ(n)
    Input: s - activity start, f - activity finish
    Output: list of activities ordered numbers [1, 4, 6, 9]'''
    n = len(s) - 1          # number of real activites; ignore the dummy
    A = [1]                 # always take a1: it finishes earliest
    k = 1                   # k = last activity taken
    for m in range(2, n+1): # look at a2, a3, ..., in order
        if s[m] >= f[k]:    # does am start after the last one taken finishes?
            A.append(m)
            k = m
    return A

def recursive_select(s,f, k, n):
    m = k + 1
    while m <= n and s[m] < f[k]:           # skip if start too early
        m = m + 1                   
    if m <= n:                              # found one that fits
        return [m] + recursive_select(s, f, m, n)
    return []                               # ran off the end: nothing left to add
