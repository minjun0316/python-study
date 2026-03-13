#백준2750 수 정렬하여 출력하기
N = int(input())
sList = []
for i in range(N):
    s = int(input())
    sList.append(s)
sList.sort()
for i in range(N):
    print(sList[i])