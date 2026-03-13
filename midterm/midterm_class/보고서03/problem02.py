class SNode:
    def __init__(self, data):
        self.__data = data
        self.__Rlink = None
        self.__Llink = None
    def setData(self, data):
        self.__data = data
    def setRlink(self, link):
        self.__Rlink = link
    def setLlink(self, link):
        self.__Llink = link
    def getData(self):
        return self.__data
    def getRlink(self):
        return self.__Rlink
    def getLlink(self):
        return self.__Llink
    
class DLinkedList:
    def __init__(self):
        self.__head = None
        self.__tail = None
        self.__count = 0

    def __del__(self):
        while self.__head:
            old = self.__head
            self.__head = old.getRlink()
            del old
        self.__tail = None
        self.__count = 0

    def isEmpty(self):
        return self.__head == None
    def countNode(self):
        return self.__count
    def frontNode(self):
        return self.__head
    def rearNode(self):
        return self.__tail
    def addRear(self, num):
        newNode = SNode(num)
        if self.isEmpty():
            self.__head = newNode
            self.__tail = newNode
        else: 
            self.rearNode().setRlink(newNode)
            newNode.setLlink(self.rearNode())
            self.__tail = newNode
        self.__count += 1
    def removeFront(self):
        if self.isEmpty():
            return
        old = self.__head
        self.__head = old.getRlink()
        del old
        if self.__head == None:
            self.__tail = None
        self.__count -= 1

    def printLinkedList(self):
        n = self.__head
        while n:
            print(n.getData(), end=' ->> ')
            n = n.getRlink()
        print('None')

    def printRevLinkedList(self):
        n = self.__tail
        while n:
            print(n.getData(), end='->>')
            n = n.getLlink()
        print('None')

if __name__ == '__main__':
    sList = DLinkedList()
    while True:
        num = int(input('임의의 정수 입력(종료: 0): '))
        if num == 0:
            break
        sList.addRear(num)
    print('### 입력된 데이터(순방향) ###')
    sList.printLinkedList()
    print('### 입력된 데이터(역방향) ###')
    sList.printRevLinkedList()
    print(f'노드의 총 개수: {sList.countNode()}')
    print(f'첫 번째 노드의 데이터: {sList.frontNode().getData()}')
    print(f'마지막 노드의 데이터: {sList.rearNode().getData()}')