import random
#삽입정렬 구현
def insertionSort(A:list):
    for i in range(1, len(A)):
        key = A[i]
        j = i-1
        while j >= 0 and A[j] > key:
            A[j+1] = A[j]
            j -= 1
        A[j+1] = key
#퀵정렬 구현
def quickSort(A:list, first, last):
    if first >= last: return
    pivot = A[last]
    i = first
    for j in range(first, last):
        if A[j] < pivot:
            A[i], A[j] = A[j], A[i]
            i += 1
    A[i], A[last] = A[last], A[i]
    quickSort(A, first, i-1)
    quickSort(A, i+1, last)
#병합정렬 구현
def mergeSort(A:list, first, last):
    if first<last:
        mid = (first+last)//2
        mergeSort(A, first, mid)
        mergeSort(A, mid+1, last)
        merge(A, first, mid, last)
#병합정렬 중 병합 구현
def merge(A:list, first, mid, last):
    i = first
    j = mid+1
    t = 0
    temp = [0 for _ in range(last - first + 1)]
    while i<=mid and j<=last:
        if A[i] <= A[j]:
            temp[t] = A[i]
            i += 1
            t += 1
        else:
            temp[t] = A[j]
            j += 1
            t += 1
    while i <= mid:
        temp[t] = A[i]
        t += 1
        i += 1
    while j <= last:
        temp[t] = A[j]
        t += 1
        j += 1
    for k in range(first, last+1):
        A[k] = temp[k-first]
#비재귀 이진 탐색 알고리즘 구현
def binarySearch(A:list, first, last, key):
    while first <= last:
        mid = (first + last)//2
        if A[mid] == key:
            return mid
        elif A[mid] > key:
            last = mid-1
        elif A[mid] < key:
            first = mid+1
    return -1

#실행부분
#임의의 겹치지 않는 난수 10개 생성
target = []
while len(target) < 10:
    num = random.randint(1, 100)
    if num not in target:
        target.append(num)
#사용할 정렬 알고리즘 랜덤으로 선택
choose = random.randint(1, 3)
#정렬하기
match choose:
    case 1: #1인 경우 삽입정렬 사용
        insertionSort(target)
    case 2: #2인 경우 퀵정렬 사용
        quickSort(target, 0, len(target)-1)
    case 3: #3인 경우 병합정렬 사용
        mergeSort(target, 0, len(target)-1)
print(f'원시 데이터: {target}')

#원하는 데이터 검색하기
while True:
    numSearch = int(input('검색 데이터 입력(검색 종료: 0): '))
    if numSearch == 0: break
    res = binarySearch(target, 0, len(target)-1, numSearch)
    if res != -1:
        print(f'검색된 데이터: {res+1}번째 {target[res]}')
    else:
        print('없다고!!!')