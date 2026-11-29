#abc486d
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

N = int(input())
dp = [[math.inf for _ in range(6002)] for _ in range(6001)]
dp[0][0] = 0
dp[0][1] = 0
for i in range(N):
    L,P = map(int,input().split())
    dp[i][0] = 0
    dp[i][1] = 0
    if i == 0:
        if L == 1:
            dp[0][L+1] = P
    else:
        for j in range(6001):
            if i != N-1:
                dp[i][j] = min(dp[i][j], dp[i-1][j])
            if L <= j:
                dp[i][j+1] = min(dp[i][j+1],dp[i-1][j]+P)

mn = math.inf
for i in range(L+1,6002):
    if dp[N-1][i] < mn:
        mn = dp[N-1][i]

if mn == math.inf:
    print(-1)
else:
    print(mn)
# print(dp[0])