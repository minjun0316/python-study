#이진 검색 트리: 검색, 삽입 (재귀, 비재귀), 데이터 삭제는 비재귀만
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

    # 데이터 검색: 재귀적 용법
    # def searchBST(self) -> None:
    #     def _searchBST(root, data):
    #         if root is None:
    #             return None
    #         elif data == root.data:
    #             return root
    #         elif data < root.data:
    #             return _searchBST(root.Llink, data)
    #         else:
    #             return _searchBST(root.Rlink, data)

    #     if not self.__root:
    #         print("\n데이터가 존재하지 않습니다.")
    #         return

    #     print("\n이진 검색 트리: 데이터 검색")
    #     while True:
    #         num = int(input('임의의 정수 입력(종료: 0): '))
    #         if num == 0:
    #             break
    #         tNode = _searchBST(self.__root, num)
    #         if tNode:
    #             print(f'{tNode.data} 키를 찾았습니다!!!')
    #         else:
    #             print('키를 찾지 못했습니다.')

    #데이터 검색: 비재귀적 용법
    def searchBST(self) -> None:
        def _searchBST(root, data):
            current = root
            while current:  # 루트부터 탐색 시작
                if data == current.data:
                    return current
                elif data < current.data:
                    current = current.Llink
                else:
                    current = current.Rlink
            return None  # 못 찾으면 None 반환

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
    # def insertBST(self) -> None:
    #     def _insertBST(root, data):
    #         if root is None:
    #             return self.DNode(data)
    #         elif data < root.data:
    #             root.Llink = _insertBST(root.Llink, data)
    #         elif data > root.data:
    #             root.Rlink = _insertBST(root.Rlink, data)
    #         return root

    #     print("\n이진 검색 트리: 데이터 삽입")
    #     while True:
    #         num = int(input('임의의 정수 입력(종료: 0): '))
    #         if num == 0:
    #             break
    #         self.__root = _insertBST(self.__root, num)

    # 데이터 삽입: 비재귀적 용법
    def insertBST(self) -> None:
        print("\n이진 검색 트리: 데이터 삽입")
        while True:
            num = int(input('임의의 정수 입력(종료: 0): '))
            if num == 0:
                break

            newNode = self.DNode(num)

            # 트리가 비어 있는 경우
            if self.__root is None:
                self.__root = newNode
                continue

            parent = None
            current = self.__root

            # 삽입할 위치 탐색
            while current:
                parent = current
                if num < current.data:
                    current = current.Llink
                elif num > current.data:
                    current = current.Rlink
                else:
                    print("중복된 데이터입니다. 삽입하지 않습니다.")
                    break
            else:
                # parent의 왼쪽 또는 오른쪽에 연결
                if num < parent.data:
                    parent.Llink = newNode
                else:
                    parent.Rlink = newNode

    # 데이터 삭제: 비재귀적 용법 (수업자료 슈도코드 그대로 구현)
    def deleteBST(self) -> None:
        def _deleteBST(root, data):
            parent = None
            delNode = root

            #삭제할 노드 탐색
            while delNode and delNode.data != data:
                parent = delNode
                if data < delNode.data:
                    delNode = delNode.Llink
                else:
                    delNode = delNode.Rlink

            if delNode is None:
                print("키를 찾지 못했습니다.")
                return root

            #단말 노드(leaf)
            if delNode.Llink is None and delNode.Rlink is None:
                if parent is None:
                    return None   # root 자체가 삭제되는 경우
                if parent.Llink == delNode:
                    parent.Llink = None
                else:
                    parent.Rlink = None
                return root

            #하나의 자식만 있는 경우
            elif delNode.Llink is None or delNode.Rlink is None:
                child = delNode.Llink if delNode.Llink else delNode.Rlink

                if parent is None:
                    return child  # root가 삭제되고 child가 새 root가 됨

                if parent.Llink == delNode:
                    parent.Llink = child
                else:
                    parent.Rlink = child
                return root

            #두 개의 자식이 있는 경우
            else:
                # 왼쪽 서브트리의 max 찾기 (predecessor)
                parentMax = delNode
                maxNode = delNode.Llink
                while maxNode.Rlink:
                    parentMax = maxNode
                    maxNode = maxNode.Rlink

                # 삭제할 노드 값 교체
                delNode.data = maxNode.data

                # 왼쪽 subtree에서 max 삭제(비재귀)
                if parentMax.Llink == maxNode:
                    parentMax.Llink = maxNode.Llink
                else:
                    parentMax.Rlink = maxNode.Llink

                return root

        # deleteBST 실행 부분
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