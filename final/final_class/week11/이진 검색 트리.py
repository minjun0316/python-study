# 클래스 설계: LinkedBSTree
class LinkedBSTree:
    class DNode:
        def __init__(self, data, Llink=None, Rlink=None):
            self.data = data
            self.Llink = Llink
            self.Rlink = Rlink

    def __init__(self):
        self.__root = None

    # 소멸자: 너비 우선 순회
    def __del__(self):
        if not self.__root:
            return
        q = [self.__root]
        while q:
            tNode = q.pop(0)
            if tNode.Llink:
                q.append(tNode.Llink)
            if tNode.Rlink:
                q.append(tNode.Rlink)
            tNode.Llink = None
            tNode.Rlink = None
            del tNode
        self.__root = None

    # 전체 노드 출력: 너비 우선 순회
    def printBSTAll(self) -> None:
        if not self.__root:
            print("\n데이터가 존재하지 않습니다.")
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

    # 데이터 검색
    def searchBST(self) -> None:
        def _searchBST(root, data):
            if root is None:
                return None
            elif data == root.data:
                return root
            elif data < root.data:
                return _searchBST(root.Llink, data)
            else:
                return _searchBST(root.Rlink, data)

        if not self.__root:
            print("\n데이터가 존재하지 않습니다.")
            return

        print("\n이진 검색 트리: 데이터 검색")
        while True:
            num = int(input('임의의 정수 입력(종료: 0): '))
            if num == 0:
                break
            tNode = _searchBST(self.__root, num)
            if tNode:
                print(f'{tNode.data} 키를 찾았습니다!!!')
            else:
                print('키를 찾지 못했습니다.')

    # 데이터 삽입: 재귀적 용법
    def insertBST(self) -> None:
        def _insertBST(root, data):
            if root is None:
                return self.DNode(data)
            elif data < root.data:
                root.Llink = _insertBST(root.Llink, data)
            elif data > root.data:
                root.Rlink = _insertBST(root.Rlink, data)
            return root

        print("\n이진 검색 트리: 데이터 삽입")
        while True:
            num = int(input('임의의 정수 입력(종료: 0): '))
            if num == 0:
                break
            self.__root = _insertBST(self.__root, num)

    # 데이터 삭제
    def deleteBST(self) -> None:
        def findMax(node):
            while node.Rlink:
                node = node.Rlink
            return node

        def _deleteBST(root, data):
            if root is None:
                return None
            if data < root.data:
                root.Llink = _deleteBST(root.Llink, data)
            elif data > root.data:
                root.Rlink = _deleteBST(root.Rlink, data)
            else:
                if root.Llink is None and root.Rlink is None:
                    return None
                elif root.Llink is None:
                    return root.Rlink
                elif root.Rlink is None:
                    return root.Llink
                else:
                    maxNode = findMax(root.Llink)
                    root.data = maxNode.data
                    root.Llink = _deleteBST(root.Llink, maxNode.data)
            return root

        if not self.__root:
            print("\n데이터가 존재하지 않습니다.")
            return

        print("\n이진 검색 트리: 데이터 삭제")
        while True:
            num = int(input('임의의 정수 입력(종료: 0): '))
            if num == 0:
                break
            self.__root = _deleteBST(self.__root, num)


# 메인 실행부
if __name__ == '__main__':
    import os
    import sys

    bst = LinkedBSTree()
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
                bst.insertBST()
            case 2:
                bst.deleteBST()
            case 3:
                bst.searchBST()
            case 4:
                bst.printBSTAll()
            case 5:
                sys.exit("\n프로그램 종료!!!")
            case _:
                print('\n잘못 선택 하셨습니다. \n')
        os.system('pause')
