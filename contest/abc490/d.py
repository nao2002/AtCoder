#abc490d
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

N,M,Y = map(int,input().split())
P = list(map(int,input().split()))

graph = defaultdict(list)

for i in range(M):
    U,V,C = map(int,input().split())
    graph[U].append((V,C))
    graph[V].append((U,C))

ans = -1
for badges in range(2**8):

    used = 0
    for i in range(8):
        if (badges >> i) % 2 == 1:
            used += P[i]
    if used > Y:
        continue

    queue = []
    idx = 0

    queue.append((1,0))

    visited = [False]*(N+1)
    visited[1] = True
    while idx < len(queue):
        pos,cost = queue[idx]
        if pos == N:
            if ans == -1:
                ans = cost
            elif cost < ans:
                ans = cost

        for nxt,color in graph[pos]:
            if not visited[nxt] and (badges >> (color-1)) % 2 == 1:
                queue.append((nxt, cost+1))
                visited[nxt] = True
        idx += 1

print(ans)