#abc486e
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
    edges = defaultdict(list)
    for i in range(M):
        U,V,C = map(int,input().split())
        edges[C].append((U,V))

    mx = [0]*(N+1)
    costs = sorted(edges.keys())

    ans = 0

    nexts = defaultdict(int)

    for cost in costs:
        for i in range(len(edges[cost])):
            u,v = edges[cost][i]
            u_v = mx[u] + cost
            v_u = mx[v] + cost

            if not u in nexts:
                nexts[u] = max(mx[u], v_u)
            else:
                nexts[u] = max(nexts[u], v_u)

            if not v in nexts:
                nexts[v] = max(mx[v], u_v)
            else:
                nexts[v] = max(nexts[v], u_v)

        for key in nexts.keys():
            mx[key] = nexts[key]
            ans = max(ans, nexts[key])
        nexts.clear()
    print(ans)
    