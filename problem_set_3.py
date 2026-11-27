times = [2, 2, 2, 2, 3, 3, 2]
assigns = [0, 0, 0, 0, 1, 1, 2]
m = 3

def compute_makespan(times, m, assign):
    # times is an array of job times of size n
    # m is the number of processors
    # assign is an array of size n whose entries are between 0 to m-1 
    # indicating the processor number for
    # the corresponding job.
    # Return: makespan of the assignment
    # your code here
    n = len(times)
    
    makespan = 0
    for i in range(m-1):
        span = 0
        for j in range(n):
            if assign[j] == i:
                span = span + times[j]
        makespan = max(makespan, span)

    return makespan