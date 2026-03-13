# 노드 정의
class DNode:
    def __init__(self, key):
        self.key = key
        self.Llink = None
        self.Rlink = None

class LinkedBST:
    def __init__(self):
        self.root = None

    # 재귀적 용법
    def searchBST_recursive(self, T, data):
        if T is None or data == T.key: # T가 None인 상황과 찾는 부분이 root에 있을 경우를 묶음
            return T
        elif data < T.key:
            return self.searchBST_recursive(T.Llink, data)
        else:
            return self.searchBST_recursive(T.Rlink, data)

    # 비재귀적 용법
    def searchBST_iterative(self, T, data):
        while T is not None:
            if data == T.key:
                return T
            elif data < T.key:
                T = T.Llink
            else:
                T = T.Rlink
        return None

    # 재귀적 용법
    def insertBST_recursive(self, T, data):
        # 루트가 비어 있는 경우
        if self.root is None:
            self.root = self.DNode(data)
            return self.root

        # 서브트리 삽입
        if T is None:
            return self.DNode(data)
        elif data < T.key:
            T.Llink = self.insertBST_recursive(T.Llink, data)
        elif data > T.key:
            T.Rlink = self.insertBST_recursive(T.Rlink, data)
        else:
            print("⚠️ 중복된 데이터입니다.")
        return T

    # 비재귀적 용법
    def insertBST_iterative(self, T, data):
        while T is not None:
            if data == T.key:
                print("error: 같은 키가 존재합니다.")
                return
            parent = T
            if data < T.key:
                T = T.Llink
            else:
                T = T.Rlink

        newNode = DNode(data)
        if parent is None:
            self.root = newNode
        elif data < parent.key:
            parent.Llink = newNode
        else:
            parent.Rlink = newNode

    def deleteBST(self, T, data):
        # 삭제할 노드 찾기
        parent = None
        delNode = T
        while delNode and delNode.key != data:
            parent = delNode
            if data < delNode.key:
                delNode = delNode.Llink
            else:
                delNode = delNode.Rlink
        if delNode is None:
            return 

        # 단말 노드
        if delNode.Llink is None and delNode.Rlink is None:
            if parent is None:
                self.root = None
            elif parent.Llink == delNode:
                parent.Llink = None
            else:
                parent.Rlink = None

        # 하나의 자식 노드
        elif delNode.Llink is None or delNode.Rlink is None:
            child = delNode.Llink if delNode.Llink else delNode.Rlink
            if parent is None:
                self.root = child
            elif parent.Llink == delNode:
                parent.Llink = child
            else:
                parent.Rlink = child

        # 두 개의 자식 노드
        else:
            # 오른쪽 서브트리에서 최소 노드 찾기
            succParent = delNode
            succ = delNode.Rlink
            while succ.Llink is not None:
                succParent = succ
                succ = succ.Llink

            delNode.key = succ.key
            # 후속 노드 삭제
            if succParent.Llink == succ:
                succParent.Llink = succ.Rlink
            else:
                succParent.Rlink = succ.Rlink

    def inorder(self, T):
        if T:
            self.inorder(T.Llink)
            print(T.key, end=' ')
            self.inorder(T.Rlink)

if __name__ == '__main__':
    import os	# system
    import sys  # exit

    bst = LinkedBST()
    while True:
        os.system('cls')
        print('\n##### 이진 검색 트리 ###')
        print('1) 데이터 삽입')
        print('2) 데이터 삭제')
        print('3) 데이터 검색')
        print('4) 전체 출력')
        print('5) 프로그램 종료\n')
        choice = int(input('메뉴 선택: '))

        match choice:
            case 1:
                while True:
                    data = int(input('데이터 입력(종료: 0): '))
                    if bst is None:
                        bst.root = bst.insertBST_recursive(bst, data)
                    

            case 2: bst.deleteBST()
            case 3: bst.searchBST()
            case 4: bst.printBSTAll()
            case 5:
                sys.exit("\n프로그램 종료!!!")
            case _: print('\n잘못 선택 하셨습니다. \n')
        os.system('pause')
