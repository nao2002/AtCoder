#abc490b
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

mx = 0
N = int(input())
A = list(map(int,input().split()))
B = list(map(int,input().split()))

for i in range(100):
    cur = 0
    for j in range(N):
        if A[(i+j)%N] == B[j]:
            cur += 1
    if cur > mx:
        mx = cur

print(mx)