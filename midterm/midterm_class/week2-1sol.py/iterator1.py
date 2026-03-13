class MyIter:
    def __init__(self, data):
        self.__data = data
        self.__pos = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.__pos>len(self.__data)-1:
            raise StopIteration
        res = self.__data[self.__pos]
        self.__pos += 1
        return res
    
sList = ['at', 3, 4]
atIter = MyIter(sList)

for a in atIter:
    print(a)