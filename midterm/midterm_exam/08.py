#백준 수 찾기 1920
#시간 제한 있으니 순차검색 구현
import sys
N = int(input())
nArr = set(map(int, sys.stdin.readline().split()))

M = int(input())
mArr = set(map(int, sys.stdin.readline().split()))

for x in mArr:
    print(1) if x in nArr else print(0)