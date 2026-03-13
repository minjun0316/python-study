class MyIterator:
    def __init__(self, data):
        self.__data = data
        self.__pos = 0

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.__pos >= len(self.__data):
            raise StopIteration
        res = self.__data[self.__pos]
        self.__pos += 1
        return res
    #클래스와 상속 개념까지 더해서 클래스를 확장하는 문제, 실습 보고서 제시

atIter = MyIterator([10, 20, 30, 40, 50])
# for item in atIter:
#     print(item)

print(atIter)