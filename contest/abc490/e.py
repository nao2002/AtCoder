#abc490e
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
A = list(map(int,input().split()))

queue = []
idx = 0

ans = 0
cur = 0
for i in range(N):
    while (idx < len(queue) and queue[idx][0] + K <= i):
        cur -= queue[idx][1]
        idx += 1
    while cur > A[i]:
        remove = min(cur - A[i], queue[idx][1])
        cur -= remove
        queue[idx][1] -= remove
        if queue[idx][1] == 0:
            idx += 1
    if cur < A[i]:
        add = A[i]-cur
        cur += add
        ans += add
        queue.append([i,add])

print(ans)