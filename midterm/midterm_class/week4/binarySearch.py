def binarySearch(A:list, First, Last, key): #이진검색 재귀적용법
    while First<=Last:#while문 정지 조건
        mid = (First + Last)//2 #중간 원소의 위치 계산 범위(first~last)에서..
        if A[mid]==key:
            return mid
        elif A[mid]>key:
            Last = mid-1
        elif A[mid]<key:
            First = mid+1
    return -1

A = [5, 9, 13, 17, 21, 28, 37, 46, 55, 88]
while True:
    num = int(input('검색 데이터 입력(검색 종료: 0)'))
    if num == 0: break
    a = binarySearch(A, 0, 9, num)
    print(f'검색된 데이터:{a+1}번째 {A[a]}')
