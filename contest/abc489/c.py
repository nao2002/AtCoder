#abc489c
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

N,Q = map(int,input().split())
rooms = []

for i in range(N):
    L,R = map(int,input().split())
    rooms.append((L, 0, i))
    rooms.append((R, 1, i))

queries = []

for i in range(Q):
    S,E = map(int,input().split())
    queries.append((S, 0, i))
    queries.append((E, 1, i))

rooms.sort(key = lambda x: (x[0], x[1]))
queries.sort(key = lambda x: (x[0], -x[1]))

# print(rooms)

ans = [0]*Q
started = 0
current = 0

r_idx = 0

q_idx = 0

while True:
    if q_idx >= len(queries):
        break
    if r_idx < len(rooms) and rooms[r_idx][0] <= queries[q_idx][0]:
        if rooms[r_idx][0] == queries[q_idx][0] and (queries[q_idx][1] == 1):
            if queries[q_idx][1] == 0:
                ans[queries[q_idx][2]] = started - current
                q_idx += 1
                continue
            else:
                ans[queries[q_idx][2]] = N - (started - ans[queries[q_idx][2]])
                q_idx += 1
                continue
        if rooms[r_idx][1] == 0:
            started += 1
            current += 1
            r_idx += 1
            continue
        else:
            r_idx += 1
            current -= 1
            continue
    else:
        if queries[q_idx][1] == 0:
            ans[queries[q_idx][2]] = started - current
            q_idx += 1
            continue
        else:
            ans[queries[q_idx][2]] = N - (started - ans[queries[q_idx][2]])
            q_idx += 1
            continue

for i in range(Q):
    print(ans[i])