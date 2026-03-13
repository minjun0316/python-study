class sNode:
    def __init__(self, data):
        self.__data = data
        self.__link = None
    def getData(self): return self.__data
    def getLink(self): return self.__link
    def setData(self, data): self.__data = data
    def setLink(self, link): self.__link = link

class singlyLinkedList:
    def __init__(self):
        self.__head = None
    def __del__(self):
        while not self.isEmpty():
            old = self.__head
            self.__head = old.getLink()
            del old
    def isEmpty(self):
        return self.__head is None
    def searchNode(self, data):
        temp = self.__head
        while temp:
            if temp.getData() == data:
                return temp
            temp = temp.getLink()
        return None
    def addFirstNode(self, data):
        rNode = sNode(data)
        rNode.setLink(self.__head)
        self.__head = rNode
    