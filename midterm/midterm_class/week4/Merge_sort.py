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