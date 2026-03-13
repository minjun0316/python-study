#단순연결리스트
class SNode:
    def __init__(self, data):
        self.__data = data
        self.__link = None
    def getData(self):
        return self.__data
    def getLink(self):
        return self.__link
    def setData(self, data):
        self.__data = data
    def setLink(self, link):
        self.__link = link

class SLinkedList:
    def __init__(self):
        self.__head = None
        self.__tail = None
        self.__count = 0
    def __del__(self):
        while self.__head:
            old = self.__head
            self.__head = old.getLink()
            del old
        self.__count = 0
        self.__tail = None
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
            self.rearNode().setLink(newNode)
            self.__tail = newNode
        self.__count += 1
    def removeFront(self):
        if self.isEmpty():
            return
        old = self.__head
        self.__head = self.__head.getLink()
        del old
        if self.__head == None:
            self.__tail = None
        self.__count -= 1
    def printLinkedList(self):
        print('[', end=' ')
        n = self.__head
        while n:
            print(n.getData(), end=' ->> ')
            n = n.getLink()
        print('NULL ]')

if __name__ == '__main__':
    sList = SLinkedList()
    while True:
        num = int(input('임의의 정수 입력(종료: 0): '))
        if num == 0: 
            break
        sList.addRear(num)
    sList.printLinkedList()
    print(f'노드의 총 개수: {sList.countNode()}')
    print(f'첫 번째 노드의 데이터: {sList.frontNode().getData()}')
    print(f'마지막 노드의 데이터: {sList.rearNode().getData()}')