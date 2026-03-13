#이진 검색을 재귀적, 비재귀적으로 구현
def binarySearchRe(A:list, first, last, key):
    if first > last: return None
    mid = (first+last)//2
    if A[mid] == key:
        return mid
    elif A[mid] > key:
        return binarySearchRe(A, first, mid-1, key)
    else:
        return binarySearchRe(A, mid+1, last, key)
    
def binarySearchIter(A:list, first, last, key):
    while first <= last:
        mid = (first+last)//2
        if A[mid] == key:
            return mid
        elif A[mid] > key:
            last = mid-1
        else:
            first = mid+1