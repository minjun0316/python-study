def binarySearch(A:list, First, Last, key):
    mid = (First + Last)//2
    if(First>Last): return -1
    if key == A[mid]:
        return mid
    elif A[mid]>key:
        return binarySearch(A, First, mid-1, key)
    elif A[mid]<key:
        return binarySearch(A, mid+1, Last, key)

A = [5, 9, 13, 17, 21, 28, 37, 46, 55, 88]
while True:
    num = int(input('검색 데이터 입력(검색 종료: 0)'))
    if num == 0: break
    a = binarySearch(A, 0, 9, num)
    print(f'검색된 데이터:{a+1}번째 {A[a]}')
