#abc490c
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

W = int(input())
S1 = list(input())
S2 = list(input())

# 置かない置かない置く置く
dp = [[0 for _ in range(4)] for _ in range(W)]

if S1[0] == ".":
    dp[0][2] = 1
if S2[0] == ".":
    dp[0][3] = 1

for i in range(1,W):
    dp[i][0] = max(dp[i-1][0],dp[i-1][1],dp[i-1][2],dp[i-1][3])
    dp[i][1] = max(dp[i-1][0],dp[i-1][1],dp[i-1][2],dp[i-1][3])
    if S1[i] == ".":
        dp[i][2] = max(dp[i-1][0],dp[i-1][1],dp[i-1][3])+1
    if S2[i] == ".":
        dp[i][3] = max(dp[i-1][0],dp[i-1][1],dp[i-1][2])+1

print(max(dp[W-1]))