class DNode():
    def __init__(self, data):
        self.__data = data
        self.__Llink = None
        self.__Rlink = None
    def getData(self):
        return self.__data
    def getLlink(self):
        return self.__Llink
    def getRlink(self):
        return self.__Rlink
    def setData(self, data):
        self.__data = data
    def setLlink(self, Llink):
        self.__Llink = Llink
    def setRlink(self, Rlink):
        self.__Rlink = Rlink

class DLinkedList():
    def __init__(self):
        self.__head = None
    def __del__(self):
        while not self.__head == None:
            old = self.__head
            self.__head = old.getRlink()
            del old
    def isEmpty(self):
        return self.__head == None
    def countNode(self):
        count = 0
        rNode = self.__head
        while rNode:
            count += 1
            rNode = rNode.getRlink()
        return count
    def frontNode(self):
        return self.__head
    def rearNode(self):
        rNode = self.__head
        while rNode.getRlink():
            rNode = rNode.getRlink()
        return rNode
    def addRear(self, num):
        newNode = DNode(num)
        if self.isEmpty():
            self.__head = newNode
        else:
            rNode = self.rearNode()
            rNode.setRlink(newNode)
            newNode.setLlink(rNode)
    def removeFront(self):
        if self.isEmpty: return
        old = self.__head
        self.__head = old.getRlink()
        secondNode = old.getRlink()
        secondNode.setLlink(None)
    def printLinkedList(self):
        rNode = self.__head
        while rNode:
            print(rNode.getData(), end=' ')
            rNode = rNode.getRlink()
        print()
    def printRevLinkedList(self):
        fNode = self.rearNode()
        while fNode:
            print(fNode.getData(), end=' ')
            fNode = fNode.getLlink()
        print()
sList = DLinkedList()
while True:
    s = int(input('원소 입력 (정지는 0): '))
    if s == 0: break
    sList.addRear(s)
sList.printLinkedList()
sList.printRevLinkedList()
sList.removeFront()
sList.printRevLinkedList()
sList.addRear(2)
sList.printRevLinkedList()
print(sList.frontNode().getData())
print(sList.rearNode().getData())
