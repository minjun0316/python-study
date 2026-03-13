#버블정렬 구현
def bubbleSort(A:list):
    for i in range(len(A)-1):
        for j in range(len(A)-1-i):
            if A[j] > A[j+1]:
                A[j], A[j+1] = A[j+1], A[j]

if __name__ == '__main__':
    import random
    sList = []
    while len(sList)<15:
        s = random.randint(1, 100)
        sList.append(s)
    print(f'정렬 전: {sList}')
    bubbleSort(sList)
    print(f'정렬 후: {sList}')