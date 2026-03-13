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

        # 삭제: 비재귀
    def deleteBST(self) -> None:
        def _deleteBST(root, data):
            if not root:
                print("\n키를 찾지 못했습니다.")
                return root

            parent = None
            node = root

            # 1) 삭제할 노드 탐색
            while node and node.data != data:
                parent = node
                if data < node.data:
                    node = node.Llink
                else:
                    node = node.Rlink

            if node is None:
                print("키를 찾지 못했습니다.")
                return root

            # ---------------------------------------
            # Case 1: 단말 노드
            # ---------------------------------------
            if node.Llink is None and node.Rlink is None:
                if parent:
                    if parent.Llink == node:
                        parent.Llink = None
                    else:
                        parent.Rlink = None
                else:
                    root = None
                return root

            # ---------------------------------------
            # Case 2: 자식 1명
            # ---------------------------------------
            if node.Llink is None or node.Rlink is None:
                child = node.Llink if node.Llink else node.Rlink

                if parent:
                    if parent.Llink == node:
                        parent.Llink = child
                    else:
                        parent.Rlink = child
                else:
                    root = child
                return root

            # ---------------------------------------
            # Case 3: 자식 2명
            # 왼쪽 서브트리에서 최대값 찾기
            # ---------------------------------------
            sParent = node
            sNode = node.Llink

            while sNode.Rlink:
                sParent = sNode
                sNode = sNode.Rlink

            # 값 교체
            node.data = sNode.data

            # 최대값 노드 삭제
            if sParent.Llink == sNode:
                sParent.Llink = sNode.Llink
            else:
                sParent.Rlink = sNode.Llink

            return root

        # 사용자 입력 처리
        print('\n이진 검색 트리: 데이터 삭제')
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