#abc486c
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

N,K = map(int,input().split())
S = list(input())

cur = ["."]*N
checking = 0

ans = 0
while (checking < len(S)):
    if cur[checking] != S[checking]:
        ans += 1
        idx = checking
        while idx < len(S):
            if S[idx] != "o":
                break
            cur[idx] = S[idx]
            idx += K
    checking += 1
print(ans)