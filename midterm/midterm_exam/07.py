#삽입정렬 구현
def insertionSort(A:list):
    for i in range(1, len(A)):
        j = i-1
        temp = A[i]
        while j>=0 and temp<A[j]:
            A[j+1] = A[j]
            j -= 1
        A[j+1] = temp

if __name__ == '__main__':
    import random
    sList = []
    while len(sList)<15:
        s = random.randint(1, 100)
        sList.append(s)
    print(f'정렬 전: {sList}')
    insertionSort(sList)
    print(f'정렬 후: {sList}')