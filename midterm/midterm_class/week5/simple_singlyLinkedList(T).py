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

class singlyLinkedList:
    def __init__(self):
        self.__head = None
    def __del__(self):
        while not self.isEmpty():
            trash = self.__head
            self.__head = trash.getLink()
            del trash
    def isEmpty(self):
        return self.__head is None
    def countNode(self):
        count = 0
        rNode = self.__head
        while rNode:
            count += 1
            rNode = rNode.getLink()
        return count
    def firstNode(self):
        return self.__head
    def lastNode(self):
        rNode = self.__head
        if self.isEmpty():
            return None
        while rNode.getLink():
            rNode = rNode.getLink()
        return rNode
    def addLast(self, num):
        newNode = SNode(num)
        if self.isEmpty():
            self.__head = newNode
        else:
            rNode = self.lastNode()
            rNode.setLink(newNode)
    def printLinkedList(self):
        if self.isEmpty():
            print('데이터가 없습니다.')
            return
        print(' ### 입력된 데이터 ### ')
        element = self.__head
        while element:
            print(f'{element.getData()} ->', end = ' ')
            element = element.getLink()
        print('Null')