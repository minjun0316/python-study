n = int(input())
sList = [int(input()) for _ in range(n)]
sList.sort()
for num in sList:
    print(num)