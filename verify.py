import sys
import math
t=list(map(int,open(sys.argv[1] if len(sys.argv)>1 else 'tour.txt').read().split()))
P=[((73*i+19*i*i)%1009,(91*i+37*i*i)%1013) for i in range(1000)]
if len(t)!=1000 or sorted(t)!=list(range(1000)) or t[0]!=0: raise ValueError("Expected a permutation of 0..999 starting at zero")
L=sum(math.dist(P[t[k]],P[t[(k+1)%1000]]) for k in range(1000))
print(L, 100*29682.57799744619/L)
