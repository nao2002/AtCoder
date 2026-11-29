#abc486b
# Source: https://github.com/nao2002/AtCoder
import sys
from collections import defaultdict
from collections import deque
import heapq
import math
from sortedcontainers import SortedList, SortedDict, SortedSet
try:
    import pypyjit
    pypyjit.set_param('max_unroll_recursion=-1')
except ImportError:
    pass
sys.setrecursionlimit(10**6)
sys.set_int_max_str_digits(0)

def input(): return (sys.stdin.readline()).rstrip()

N,M = map(int,input().split())
A = list(map(int,input().split()))

cur = set(A)
for i in range(M):
    X,Y = map(int,input().split())
    cur.remove(X)
    cur.add(Y)

ans = list(cur)
print(*sorted(ans))