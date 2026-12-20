#abc488c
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
S = list(input())

one_counts = S.count("1")

one = 0
for i in range(one_counts):
    if S[i] == "1":
        one += 1
ans = N
for i in range(1+N-one_counts):
    if i != 0:
        if S[i-1] == "1":
            one -= 1
        if S[i+(one_counts-1)] == "1":
            one += 1
    ans = min(ans,one_counts-one)
print(ans)