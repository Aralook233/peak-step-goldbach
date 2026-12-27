import itertools

def peaks(g):
    # g 0-indexed length L; candidate i=1..L-2
    return sum(1 for i in range(1,len(g)-1) if g[i]>g[i-1] and g[i]>g[i+1])

def possible_counts(n, sym=False):
    # use gap values 1,2,3 (enough to decide strict comparisons? patterns on {1,2} suffice for peak patterns)
    L=n-1
    cnt=set()
    if sym:
        half=(L+1)//2
        for tup in itertools.product([1,2], repeat=half):
            if L%2==1:
                g=list(tup)+list(tup[-2::-1])
            else:
                g=list(tup)+list(tup[::-1])
            cnt.add(peaks(g))
    else:
        for tup in itertools.product([1,2], repeat=L):
            cnt.add(peaks(list(tup)))
    return sorted(cnt)

for n in range(4,15):
    print(n, 'arb', possible_counts(n,False), 'sym', possible_counts(n,True))
