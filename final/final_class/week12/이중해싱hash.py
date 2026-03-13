# 클래스 설계: HashOpenAddressing
class HashOpenAddressing: 
    def __init__(self, n:int):
        self.__table = [ None for i in range(n) ]
        self.__count = 0
        self.__DELETED = -54321

    # 해시 함수
    def __Hash(self, i:int, num) -> int:
        h1 = 1 + (num % (len(self.__table) - 1))
        return (num % len(self.__table) + i * h1) % len(self.__table)

    # 데이터 삽입.삭제.검색
    def insert(self, num):
        i = 0
        while i < len(self.__table):
            j = self.__Hash(i, num)
            if self.__table[j] is None or self.__table[j] == self.__DELETED:
                self.__table[j] = num
                self.__count += 1
                return j
            i += 1
        return

    def delete(self, num):
        i = 0
        while i < len(self.__table):
            j = self.__Hash(i, num)
            if self.__table[j] == num:
                self.__table[j] = self.__DELETED
                self.__count -= 1
                return j
            elif self.__table[j] is None:
                return
            i += 1
        return

    def search(self, num):
        i = 0
        while i < len(self.__table):
            j = self.__Hash(i, num)
            if self.__table[j] == num:
                return num
            elif self.__table[j] is None:
                return None
            i += 1
        return None
    
    # 전체 출력
    def output(self) -> None:
        print(f'count({self.__count}): {self.__table}')