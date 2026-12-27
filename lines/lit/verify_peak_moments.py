import itertools, numpy as np
for n in range(4,10):
 vals=[]
 for p in itertools.permutations(range(n)):
  N=sum(p[i]>p[i-1] and p[i]>p[i+1] for i in range(1,n-1))
  vals.append(N)
 a=np.array(vals)
 print(n,'mean',a.mean(),'var',a.var(),'formula mean',(n-2)/3,'var',2*(n+1)/45)
