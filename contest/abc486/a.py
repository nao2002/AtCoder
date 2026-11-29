#abc486a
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
S = input()

ans = []

for i in range(N):
    if S[i] == "A":
        ans.append("Alpha")
    elif S[i] == "B":
        ans.append("Bravo")
    else:
        ans.append("Charlie")
print(*ans)