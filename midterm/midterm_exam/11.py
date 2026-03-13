def mergeSort(A:list, first, last):
    if first < last:
        mid = (first+last)//2
        mergeSort(A, first, mid)
        mergeSort(A, mid+1, last)
        merge(A, first, mid, last)

def merge(A:list, first, mid, last):
    i, j, t = first, mid+1, 0
    temp = [0]*(last-first+1)
    while i<=mid and j<=last:
        if A[i]<=A[j]:
            temp[t] = A[i]
            i += 1
            t += 1
        else:
            temp[t] = A[j]
            j += 1
            t += 1
    while i <= mid:
        temp[t] = A[i]
        i += 1
        t += 1
    while j <= last:
        temp[t] = A[j]
        j += 1
        t += 1
    for k in range(first, last+1):
        A[k] = temp[k-first]

if __name__ == '__main__':
    import random
    sList = []
    while len(sList)<15:
        s = random.randint(1, 100)
        sList.append(s)
    print(f'정렬 전: {sList}')
    mergeSort(sList, 0, len(sList)-1)
    print(f'정렬 후: {sList}')