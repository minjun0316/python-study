#선택정렬 구현하기
def selectionSort(A:list):
    for i in range(len(A)-1):
        min = i
        for j in range(i+1, len(A)):
            if A[min] > A[j]:
                min = j
        A[min], A[i] = A[i], A[min]

if __name__ == '__main__':
    import random
    sList = []
    while len(sList)<15:
        s = random.randint(1, 100)
        sList.append(s)
    print(f'정렬 전: {sList}')
    selectionSort(sList)
    print(f'정렬 후: {sList}')