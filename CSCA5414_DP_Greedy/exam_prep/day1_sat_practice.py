"""
Day 1, step 1 — evaluate + DPLL from a blank file (~35 min, no notes)

Format (same as Problem Set 4):
  variables are 1..n
  literal  3 means x3,   -3 means NOT x3
  a clause is a list of literals, joined by OR
  a formula is a list of clauses, joined by AND
  a (partial) truth assignment is a dict {variable: True/False};
  variables missing from the dict are unassigned

Run:  python day1_sat_practice.py
"""

def evaluate_literal(l, assign):
    literal = abs(l)
    if literal not in assign:
        return 0

    if assign[literal]:
        if l > 0:
            return 1
        else:
            return -1
    else:
        if l > 0:
            return -1
        else:
            return 1
    


def evaluate(clauses, assign):
    """
    Return  1  if every clause already has a true literal (formula satisfied)
           -1  if some clause has ALL its literals false (dead end)
            0  otherwise (undecided: no clause is false yet, at least one is still open)
    """
    raise NotImplementedError
    unresolved = False
    


def dpll(clauses, n, assign=None, j=1):
    """
    Try x_j = True, then x_j = False. After each choice:
      evaluate says  1 -> return (True, that assignment)
      evaluate says  0 -> recurse on j + 1; if that succeeds, pass its answer up
      evaluate says -1 -> give up on this choice
    Nothing worked -> (False, None).
    Top-level call: dpll(clauses, n)
    """
    raise NotImplementedError


# ---------------------------------------------------------------- tests
if __name__ == '__main__':
    import itertools, random

    def check(name, got, want):
        print(('ok   ' if got == want else 'FAIL ') + name + ('' if got == want else '   got %r, want %r' % (got, want)))
        return got == want

    try:
        print('--- evaluate')
        f = [[1, -2, 3], [-1, 2]]
        check('all assigned, satisfied', evaluate(f, {1: True, 2: True, 3: False}), 1)
        check('all assigned, clause 2 false', evaluate(f, {1: True, 2: False, 3: False}), -1)
        check('x1 unassigned rescues clause 1', evaluate(f, {2: False, 3: False}), 0)
        check('empty assignment', evaluate(f, {}), 0)
        check('one clause false is enough', evaluate([[1], [2]], {1: False}), -1)
        check('satisfied before all assigned', evaluate([[1, 2], [1, 3]], {1: True}), 1)

        print('--- dpll')
        check('(x1 or x2) and not x1', dpll([[1, 2], [-1]], 2), (True, {1: False, 2: True}))
        check('x1 and not x1', dpll([[1], [-1]], 1), (False, None))
        check('x1', dpll([[1]], 1), (True, {1: True}))
        ok, a = dpll([[1, -2, 3], [-1, 2], [-3]], 3)
        check('needs a backtrack on x3', ok and evaluate([[1, -2, 3], [-1, 2], [-3]], a) == 1, True)

        random.seed(1)
        bad = 0
        for _ in range(300):
            n = random.randint(1, 6)
            cl = [[random.choice([1, -1]) * random.randint(1, n) for _ in range(3)] for _ in range(random.randint(1, 12))]
            brute = any(all(any(bits[abs(l) - 1] == (l > 0) for l in c) for c in cl)
                        for bits in itertools.product([True, False], repeat=n))
            ok, a = dpll(cl, n)
            if ok != brute or (ok and evaluate(cl, a) != 1):
                bad += 1
                if bad == 1:
                    print('     first mismatch:', cl, 'n =', n, 'brute force says', brute, 'yours', (ok, a))
        check('300 random formulas vs brute force (mismatches)', bad, 0)
    except NotImplementedError:
        print('     ^ not written yet')
