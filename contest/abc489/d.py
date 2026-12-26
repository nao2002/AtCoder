#abc489d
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
A = list(map(int,input().split()))
leafs = []
counts = [0]*N
tree = [-1]*N
rtree = defaultdict(list)
tops = []

for i in range(N):
    tree[i] = A[i]-1
    rtree[A[i]-1].append(i)

visited = [-1]*N

checked = set()
def find_end(pos):
    nxt = tree[pos]
    if nxt == -1:
        return pos
    if nxt in checked:
        return pos
    checked.add(nxt)
    return find_end(nxt)

ans = 0

def rev(pos, value, need):
    global ans
    nexts = rtree[pos]
    for nxt in nexts:
        if visited[nxt] != -1:
            ans += value - visited[nxt] + 1
            continue
        visited[nxt] = value+1
        if nxt == need:
            ans += value - visited[nxt] + 1
        rev(nxt, value+1, need)

for i in range(N):
    if visited[i] == -1:
        checked.clear()
        checked.add(i)
        end = find_end(i)
        visited[end] = 1
        rev(end, 1, tree[end])

print(ans)