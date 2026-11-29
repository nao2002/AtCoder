#abc486f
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

T = int(input())

for _ in range(T):
    N,M = map(int,input().split())
    data = []
    for i in range(N):
        A,B = map(int,input().split())
        data.append((A,B))

    data.sort(key=lambda x: x[0], reverse=True)

    remain = M
    ans = 0
    continuos = [0]*N
    d = defaultdict(list)
    for i in range(N):
        if i == 0:
            cur = remain
            remain -= min(cur, data[0][1]-1)
            ans += min(cur, data[0][1]-1)
        else:
            if data[i][0] + min(remain, data[i][1]-1) >= data[i-1][0]:
                add = data[i-1][0] - (data[i][0]-1)
                remain -= add
                ans += add
                continuos[i] = continuos[i-1] + 1
                d[continuos[i]].append(i)
            else:
                cur = remain
                remain -= min(cur, data[i][1]-1)
                ans += min(cur, data[i][1]-1)

    keys = sorted(d.keys())

    for key in keys:
        for idx in d[key]:
            