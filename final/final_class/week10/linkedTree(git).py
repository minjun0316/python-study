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
        if not self.__root:
            return
        q = [self.__root]
        while q:
            tNode = q.pop(0)
            if tNode.Llink:
                q.append(q.Llink)
            if tNode.Rlink:
                q.append(q.Rlink)
            del tNode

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
        stack = []

        for token in postfix:
            if not isOperator(token):  # 피연산자라면
                node = self.DNode(token)
                stack.append(node)
            else:  # 연산자라면
                if len(stack) < 2:
                    print("잘못된 후위 표기식입니다.")
                    return
                right = stack.pop()
                left = stack.pop()
                node = self.DNode(token, left, right)
                stack.append(node)

        if len(stack) != 1:
            print("후위식 오류: 스택에 남은 노드 수가 올바르지 않습니다.")
            return
        self.__root = stack.pop()

    # 깊이 우선 순회: 전위 순회 (N-L-R)
    def Preorder(self) -> None:
        def _Preorder(tNode):
            if tNode:
                print(tNode.data, end=' ')
                _Preorder(tNode.Llink)
                _Preorder(tNode.Rlink)
        _Preorder(self.__root)
        print()

    # 깊이 우선 순회: 중위 순회 (L-N-R)
    def Inorder(self) -> None:
        def _Inorder(tNode):
            if tNode:
                _Inorder(tNode.Llink)
                print(tNode.data, end=' ')
                _Inorder(tNode.Rlink)
        _Inorder(self.__root)
        print()

    # 깊이 우선 순회: 후위 순회 (L-R-N)
    def Postorder(self) -> None:
        def _Postorder(tNode):
            if tNode:
                _Postorder(tNode.Llink)
                _Postorder(tNode.Rlink)
                print(tNode.data, end=' ')
        _Postorder(self.__root)
        print()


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
    BTree.Preorder()

    print('Inorder   :', end=' ')
    BTree.Inorder()

    print('Postorder :', end=' ')
    BTree.Postorder()

    print('Levelorder:', end=' ')
    BTree.Levelorder()