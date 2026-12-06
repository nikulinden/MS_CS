T = [2, 3, 4, 6, 2, 2]
m = 2

def greedy_load_balance(T, m):
    """
    Assign each job to the machine that is least busy at that moment
    (Erickson J.1, GreedyLoadBalance).

    Input:
        T: a list of job running times, in the order the jobs arrive.
           Example: [2, 3, 4, 6, 2, 2]
        m: the number of machines (an integer, at least 1)

    Output:
        A: a list the same length as T. A[j] is the machine job j goes to.
           Machines are numbered 0 to m-1 (Python counts from 0; the book uses 1 to m).
           Example: [0, 1, 2, 0, 1, 2]

    Steps (same as the pseudocode):
        1. Every machine starts with total 0.
        2. For each job, in order:
             find the machine with the smallest total (arg min),
             give the job to it,
             add the job's time to that machine's total.

    Running time: O(n * m), because finding the least busy machine
    looks at all m machines for each of the n jobs.
    """
    n = len(T)

    # for i <- 1 to m: Total[i] <- 0
    Total = []
    for i in range(m):
        Total.append(0)

    A = [0]*n                   # one entry per job, filled in below

    # for j <- 1 to n
    for j in range(n):
        # mini <- arg min_i Total[i] (which machine has the smallest total)
        mini = 0
        for i in range(m-1):
            if Total[i] < Total[mini]:
                mini = i

        # A[j] <- mini
        A[j] = mini

        # Total[mini] <- Total[mini] + T[j]
        Total[mini] = Total[mini] + T[j]

        # Total[mini] <- Total[mini] + T[j]
        print(F"jobs {T[j]} -> machine {mini} totals: {Total}")
    
    print (f"assignment list: {A}, makespan: {max(Total)}")

    return (Total, A)


def sorted_greedy_load_balance(T, m):
    """
    Same as greedy_load_balance, but the longest jobs go first
    (Erickson J.1, SortedGreedyLoadBalance).

    Input and output: same as greedy_load_balance. A[j] refers to the
    j-th job in the SORTED order, not the original order.
    """
    # sort T in descreasing order
    T_sorted = sorted(T, reverse=True)
    return greedy_load_balance(T_sorted, m)

greedy_load_balance(T, m)
sorted_greedy_load_balance(T, m)