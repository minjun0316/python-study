class DNode:
    def __init__(self, data):
        self.__data = data
        self.__Llink = None
        self.__Rlink = None
    def getData(self):          return self.__data      # getattr(DNode, '__data')
    def getLlink(self):         return self.__Llink     # getattr(DNode, '__Llink')
    def getRlink(self):         return self.__Rlink     # getattr(DNode, '__Rlink')
    def setData(self, data):    self.__data = data      # setattr(DNode, '__data', 'data')
    def setLlink(self, Llink):  self.__Llink = Llink    # setattr(DNode, '__Llink', 'Llink')
    def setRlink(self, Rlink):  self.__Rlink = Rlink    # setattr(DNode, '__Rlink', 'Rlink')

# 이중 연결 리스트: DLinkedList(head)
class DLinkedList:
    def __init__(self):          # 생성자
        self.__head = None       # 첫 번째 노드
        self.__tail = None     # 맨 마지막 노드
        self.__count = 0       # 노드의 총 개수

    # 소멸자: 전체 노드 삭제
    def __del__(self):
        while not self.isEmpty():
            old = self.__head
            self.__head = old.getRlink()
            del old
            self.__count -= 1
        self.__tail = None

    # 빈 리스트 여부 판단
    def isEmpty(self) -> bool:
        return self.__head == None

    # 탐색: 노드의 총 개수(count)
    def countNode(self) -> int:
        return self.__count

    # 탐색: 첫 번째 노드(head)
    def frontNode(self) -> DNode:
        if self.isEmpty():
            return None
        return self.__head


    # 삽입: 맨 마지막 노드
    def addRear(self, num):
        newNode = DNode(num)
        if self.isEmpty():
            self.__head = newNode
            self.__tail = newNode
        else:
            rNode = self.__tail
            rNode.setRlink(newNode)
            newNode.setLlink(rNode)
            self.__tail = newNode
        self.__count += 1
            
    # 삭제: 첫 번째 노드(head)
    def removeFront(self) -> None:
        if self.isEmpty():
            return
        
        old = self.__head
        self.__head = old.getRlink()
        if self.__head:
            self.__head.setLlink(None)
        else:
            self.__tail = None
        self.__count -= 1

        del old

    # 출력: 리스트 전체 노드의 데이터(순방향)
    def printLinkedList(self) -> None:
        if self.isEmpty():
            print('입력된 데이터가 없습니다...')
            return
        
        print(f'\n### 입력된 데이터(순방향): {self.countNode()} ###')
        tNode = self.__head
        while tNode:
            print(f'{tNode.getData()} ->>', end=' ')
            tNode = tNode.getRlink()
        print(' None')
        
    # 출력: 리스트 전체 노드의 데이터(역방향)
    def printRevLinkedList(self) -> None:
        if self.isEmpty():
            print('입력된 데이터가 없습니다...')
            return
        
        print(f'\n### 입력된 데이터(역방향): {self.countNode()} ###')
        rNode = self.__tail
        while rNode:
            print(f'{rNode.getData()} ->>', end=' ')
            rNode = rNode.getLlink()
        print(' None')

if __name__ == '__main__':
    # __head = None
    dList = DLinkedList()

    while (True):
        num = int(input('임의의 정수 입력(종료: 0): '))
        if num == 0 :
            break
        # 맨 마지막 노드로 삽입
        dList.addRear(num)

    # 전체 원소 출력
    dList.printLinkedList()         # 순방향 출력
    dList.printRevLinkedList()      # 역방향 출력

    # del dList
	# dList.__del__()