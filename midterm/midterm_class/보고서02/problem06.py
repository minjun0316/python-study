import bisect
N = int(input())
tList = list(map(int, input().split()))

M = int(input())
sList = list(map(int, input().split()))

tList.sort()

#판단 실행
for x in sList:
    idx = bisect.bisect_left(tList, x)
    if idx<N and tList[idx]==x:
        print('1')
    else:
        print('0')