# 순차 자료 구조 이진트리 구현
class SeqBinaryTree:
    def __init__(self, max_size=100):
        self.tree = [None] * max_size   # 트리를 저장할 리스트
        self.root_index = 1             # 루트는 인덱스 1부터 (편의상)
        self.max_size = max_size

    # 노드 삽입
    def insert(self, index, data):
        if index >= self.max_size:
            print("트리 용량 초과!")
            return
        self.tree[index] = data

    # 전위 순회 (N-L-R)
    def preorder(self, index):
        if index < self.max_size and self.tree[index] is not None:
            print(self.tree[index], end=' ')
            self.preorder(index * 2)
            self.preorder(index * 2 + 1)

    # 중위 순회 (L-N-R)
    def inorder(self, index):
        if index < self.max_size and self.tree[index] is not None:
            self.inorder(index * 2)
            print(self.tree[index], end=' ')
            self.inorder(index * 2 + 1)

    # 후위 순회 (L-R-N)
    def postorder(self, index):
        if index < self.max_size and self.tree[index] is not None:
            self.postorder(index * 2)
            self.postorder(index * 2 + 1)
            print(self.tree[index], end=' ')

    # 너비우선 순회 (Level Order)
    def levelorder(self):
        for i in range(self.root_index, self.max_size):
            if self.tree[i] is not None:
                print(self.tree[i], end=' ')
        print()