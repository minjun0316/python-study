# 깊이 우선 순회(전위, 중위, 후위)의 비재귀적 용법 구현# 이진 트리 구현, 너비 우선 순회
# 클래스 설계: LinkedBTree
class LinkedBTree:
    class DNode:
        def __init__(self, data, Llink=None, Rlink=None):
            self.data = data
            self.Llink = Llink
            self.Rlink = Rlink

    def __init__(self):
        self.__root = None

    # 소멸자
    def __del__(self):
        self.__root = None

    # 너비 우선 순회: 비재귀적 용법 (Level-order)
    def Levelorder(self) -> None:
        if not self.__root:
            print("트리가 비어 있습니다.")
            return

        q = [self.__root]
        while q:
            tNode = q.pop(0)
            print(tNode.data, end=' ')
            if tNode.Llink:
                q.append(tNode.Llink)
            if tNode.Rlink:
                q.append(tNode.Rlink)
        print()

    # 이진 트리(수식 트리) 생성: 스택 구조
    def makeLinkedBTree(self, postfix) -> None:
        def isOperator(op) -> bool:
            return op in ['+', '-', '*', '/']

        postfix = postfix.split()
        s = []

        for token in postfix:
            if not isOperator(token):  
                node = self.DNode(token)
                s.append(node)
            else: 
                if len(s) < 2:
                    print("잘못된 후위 표기식입니다.")
                    return
                right = s.pop()
                left = s.pop()
                node = self.DNode(token, left, right)
                s.append(node)

        if len(s) != 1:
            print("후위식 오류: 스택에 남은 노드 수가 올바르지 않습니다.")
            return
        self.__root = s.pop()

    # 깊이 우선 순회: 전위 순회 (N-L-R), 비재귀
    def preorder_nonrec(self):
        if not self.__root:
            return
        s = [self.__root]
        while s:
            node = s.pop()
            print(node.data, end=' ')
            if node.Rlink:
                s.append(node.Rlink)
            if node.Llink:
                s.append(node.Llink)
        print()

    # 깊이 우선 순회: 중위 순회 (L-N-R)
    def inorder_nonrec(self):
        s = []
        node = self.__root
        while True:
            if node:
                s.append(node)
                node = node.Llink
            elif s:
                node = s.pop()
                print(node.data, end=' ')
                node = node.Rlink
            else:
                break
        print()
        

    # 깊이 우선 순회: 후위 순회 (L-R-N)
    def postorder_nonrec(self):
        if not self.__root:
            return
        s = []
        Node = self.__root
        while True:
            while Node:
                s.append(Node)
                Node = Node.Llink
            while s:
                pre = Node
                Node = s.pop()
                if Node.Rlink:
                    if Node.Rlink == pre:
                        print(Node.data, end=' ')
                    else:
                        s.append(Node)
                        Node = Node.Rlink
                        break
                else: print(Node.data, end=' ')
            if not s:
                break


# ================================
# 실행부
# ================================
if __name__ == '__main__':
    postfix = input('트리를 구성할 후위 수식: ')

    # 트리 생성
    BTree = LinkedBTree()
    BTree.makeLinkedBTree(postfix)

    # 순회 출력
    print('Preorder  :', end=' ')
    BTree.preorder_nonrec()

    print('Inorder   :', end=' ')
    BTree.inorder_nonrec()

    print('Postorder :', end=' ')
    BTree.postorder_nonrec()

    print('Levelorder:', end=' ')
    BTree.Levelorder()