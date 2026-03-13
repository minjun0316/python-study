#힙정렬
import random

def percolateDown(SList, root, end): 
    child = 2 * root + 1       # 왼쪽 자식
    right = 2 * root + 2       # 오른쪽 자식

    if child <= end:
        if right <= end and SList[child] < SList[right]:
            child = right       # 더 큰 자식 선택

        # 부모보다 자식이 크면 교환 후 하향 이동
        if SList[root] < SList[child]:
            SList[root], SList[child] = SList[child], SList[root]
            percolateDown(SList, child, end)


def buildHeap(SList):
    n = len(SList)
    for i in range(n // 2, -1, -1):   # 부모 노드부터 역순으로 하향 조정
        percolateDown(SList, i, n - 1)
    print(f"buildHeap: {SList}")


def HeapSort(SList):
    n = len(SList)
    buildHeap(SList)
    for i in range(n - 1, 0, -1):
        SList[0], SList[i] = SList[i], SList[0]  # 루트(최대값)과 끝 노드 교환
        percolateDown(SList, 0, i - 1)  # 나머지 구간 최대 힙으로 재구성


if __name__ == "__main__":
    sList = [random.randint(0, 99) for _ in range(10)]

    print(f"정렬 전: {sList}")
    HeapSort(sList)
    print(f"정렬 후: {sList}")