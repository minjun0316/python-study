class Cal:
    def __init__(self, first=0, second=0):
        self.__first = first
        self.__second = second

    def getFirst(self): return self.__first

    def getSecond(self): return self.__second

    def add(self): return self.__first + self.__second

    def sub(self): return self.__first - self.__second

    def mul(self): return self.__first * self.__second

    def div(self): return self.__first / self.__second

class NewCal(Cal):
    def div(self):
        if self.getSecond() == 0:
            return 0
        return self.getFirst() / self.getSecond()

    def pow(self):
        return self.getFirst() ** self.getSecond()

a, b = input("두 개의 정수를 입력하세요").split()
a = int(a)
b = int(b)
cal = NewCal(a, b)

print(f"{a}+{b}={cal.add()}")
print(f"{a}-{b}={cal.sub()}")
print(f"{a}*{b}={cal.mul()}")
print(f"{a}/{b}={cal.div()}")
print(f"{a}**{b}={cal.pow()}")