import sys

N = int(sys.stdin.readline())
nArr = set(map(int, sys.stdin.readline().split()))

M = int(sys.stdin.readline())
mArr = list(map(int, sys.stdin.readline().split()))

for x in nArr:
    print(1) if x in nArr else print(0)

