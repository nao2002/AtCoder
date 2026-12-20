#abc488d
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
P = list(map(int,input().split()))

graph = defaultdict(list)
rev_graph = defaultdict(list)

hq = []
cnt = [0]*N
for i in range(N):
    graph[i].append(P[i]-1)
    rev_graph[P[i]-1].append(i)

visited = [False]*N
counter = [0]*N

ans = 0
def dfs(pos):
    for nxt in graph[pos]:
        if not visited[nxt]:
            visited[nxt] = True
            counter[nxt] = counter[pos]+1
            return dfs(nxt)
        elif nxt == pos:
            return pos, 1
        else:
            # print(f"{pos}, {nxt}, {counter}")
            return pos, (counter[pos]+1)-counter[nxt]

def one_cycle(start):
    global ans
    results = defaultdict(int)
    counter[start] = 1
    visited[start] = True
    end, mod = dfs(start)
    # print(counter)
    checked = set()
    checked.add(end)
    def rev(pos, cnt):
        results[cnt] += 1
        for nxt in rev_graph[pos]:
            if not nxt in checked:
                visited[nxt] = True
                checked.add(nxt)
                rev(nxt, (cnt+1)%mod)
    rev(end, 0)
    for cnt in results.values():
        tmp = 0
        for i in range(1,cnt):
            tmp += i
        ans += tmp

for i in range(N):
    if not visited[i]:
        one_cycle(i)
print(ans)