class DNode:
    def __init__(self, key):
        self.key = key
        self.Llink = None
        self.Rlink = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def search(self, T, key):
        if (T is None) or (key == T.key):
            return T
        elif key < T.key:
            return self.search(T.Llink, key)
        else:
            return self.search(T.Rlink, key)
        
    # def searchBST_iter(T, data): #비재귀적
    #     while T is not None:
    #         if data == T.key:
    #             return T
    #         elif data < T.key:
    #             T = T.Llink
    #         else:
    #             T = T.Rlink
    #     return None
        

    def insert(self, T, key):
        if T is None:
            return DNode(key)
        elif key < T.key:
            T.Llink = self.insert(T.Llink, key)
        elif key > T.key:
            T.Rlink = self.insert(T.Rlink, key) #T is None일 때 DNode가 리턴되어서 연결됨. (역행하면서 연결)
        return T
    
    # def insertBST_iter(T, data): #비재귀
    #     parent = None
    #     current = T

    #     while current is not None:
    #         if data == current.key:
    #             print("error: 중복된 데이터입니다.")
    #             return T
    #         parent = current
    #         if data < current.key:
    #             current = current.Llink
    #         else:
    #             current = current.Rlink

    #     newNode = DNode(data)
    #     if parent is None:
    #         T = newNode
    #     elif data < parent.key:
    #         parent.Llink = newNode
    #     else:
    #         parent.Rlink = newNode

    #     return T

    def delete(self, T, key):
        if T is None:
            return None
        if key < T.key:
            T.Llink = self.delete(T.Llink, key)
        elif key > T.key:
            T.Rlink = self.delete(T.Rlink, key)
        else:
            if (T.Llink is None) and (T.Rlink is None):  # 단말
                return None
            elif T.Llink is None:                   # 오른쪽 자식만
                return T.Rlink
            elif T.Rlink is None:                   # 왼쪽 자식만
                return T.Llink
            else:                                   # 두 자식
                maxNode = self.findMax(T.Llink)
                T.key = maxNode.key
                T.Llink = self.delete(T.Llink, maxNode.key)
        return T

    def findMax(self, T):
        while T.Rlink:
            T = T.Rlink
        return T

    def inorder(self, T):
        if T:
            self.inorder(T.Llink)
            print(T.key, end=' ')
            self.inorder(T.Rlink)


# 실행부
if __name__ == "__main__":
    bst = BinarySearchTree()
    dataList = [55, 20, 70, 17, 40, 7, 10, 60]

    for d in dataList:
        bst.root = bst.insert(bst.root, d)

    print("중위 순회 (삽입 후): ", end='')
    bst.inorder(bst.root)
    print()

    key = 40
    result = bst.search(bst.root, key)
    print(f"{key} 탐색 결과:", "성공" if result else "실패")

    bst.root = bst.delete(bst.root, 20)
    print("중위 순회 (삭제 후): ", end='')
    bst.inorder(bst.root)
    print()