class SATInstance:
    # Constructor: provide n the number of variables and
    # an initial list of clauses.
    # Note that variable numbers will go from 1 to n inclusive.
    # we can add clauses using the add_clause method.
    def __init__(self, n, clauses):
        self.n = n
        self.m = len(clauses)
        self.clauses = clauses
        assert self.is_valid()
    # is_valid
    # Check if all clauses are correct.
    # literals in each clause must be between 1 and n or -n and -1 
    def is_valid(self):
        assert self.n >= 1
        assert self.m >= 0
        for c in self.clauses:
            for l in c:
                assert (1 <= l and l <= self.n) or (-self.n <= l and l <= -1)
        return True
    
    # add_clause
    # Add a new clause to the list of clauses
    def add_clause(self, c):
        #check the clause we are adding.
        for l in c:
            assert (1 <= l and l <= self.n) or (-self.n <= l and l <= -1)
        self.clauses.append(c)
    
    ## Function: evaluate_literal
    # Evaluate a literal against a partial truth assignment
    # return 0 if the partial truth assignment does not have the variable corresponding to the literal
    # return 1 if the partial truth assignment has the variable and the literal is true
    # return -1 if the partial truth assignment has the variable and the literal is false
    def evaluate_literal(self, partial_truth_assignment, literal):
        var = abs(literal) # literal may be negated. First remove any negation using abs
        if var not in partial_truth_assignment:
            return 0
        v = partial_truth_assignment[var]
        if 1 <= literal <= self.n:
            return 1 if v else -1
        else:
            return -1 if v else 1
    
    # Function: evaluate
    # See description above: partial_truth_assignment is a dictionary from 1 .. n to true/false.
    # since it is partial, we may have variables with no truth assignments.
    # use evaluate_literal function as a useful primitive
    # return +1 if the formula is already satisfied under partial_truth_assignment: i.e, all clauses are true
    # return 0 if formula is indeterminate under partial_truth_assignment, all clauses are true or unresolved and at least one clause is unresolved.
    # return -1 if formula is already violated under partial_truth_assignment, i.e, at least one clause is false
    def evaluate(self, partial_truth_assignment):
        unresolved = False
        for clause in self.clauses:
            clause_has_true = False
            clause_has_unassigned = False

            for literal in clause:
                value = self.evaluate_literal(partial_truth_assignment, literal)
                if value == 1:
                    clause_has_true = True

                if value == 0:
                    clause_has_unassigned = True

            if clause_has_true:
                pass
            elif clause_has_unassigned:
                unresolved = True
            else:
                return -1
        if unresolved:
            return 0
        
        return 1
                    
def extend_truth_assignment(truth_assign, j, b):
    truth_assign[j] = b
    return truth_assign
    
def forget_var_in_truth_assign(truth_assign, j):
    # remove variable from a dictionary
    if j in truth_assign:
        del truth_assign[j]
    return truth_assign

def dpll_algorithm(formula, partial_truth_assign, j):
    print("j is "+str(j))
    assert 1 <= j and j <= formula.n
    assert j not in partial_truth_assign

    # --- Try x_j = True  (pseudocode: truth_assign0, e0) ---
    extend_truth_assignment(partial_truth_assign, j, True)
    e0 = formula.evaluate(partial_truth_assign)
    if e0 == 1:                        # satisfied
        return True, partial_truth_assign
    if e0 == 0:                        # indeterminate -> go one level deeper
        result, final_truth_assign = dpll_algorithm(formula, partial_truth_assign, j+1)
        if result:
            return True, final_truth_assign

    # --- Try x_j = False  (pseudocode: truth_assign1, e1) ---
    # same pattern as above, with False
    extend_truth_assignment(partial_truth_assign, j, False)
    e1 = formula.evaluate(partial_truth_assign)
    if e1 == 1:
        return True, partial_truth_assign
    if e1 == 0:
        result, final_truth_assign = dpll_algorithm(formula, partial_truth_assign, j+1)
        if result:
            return True, final_truth_assign

    # --- Both failed: clean up x_j, report failure ---
    forget_var_in_truth_assign(partial_truth_assign, j)
    return False, None

def solve_formula(formula):
    return dpll_algorithm(formula, {}, 1)