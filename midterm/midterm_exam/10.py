def quickSort(A:list, first, last):
    if first >= last:
        return
    pivot = A[last]
    i = first
    for j in range(first, last):
        if A[j] < pivot:
            A[i], A[j] = A[j], A[i]
            i += 1
    A[i], A[last] = A[last], A[i]
    quickSort(A, first, i-1)
    quickSort(A, i+1, last)

if __name__ == '__main__':
    import random
    sList = []
    while len(sList)<15:
        s = random.randint(1, 100)
        sList.append(s)
    print(f'정렬 전: {sList}')
    quickSort(sList, 0, len(sList)-1)
    print(f'정렬 후: {sList}')