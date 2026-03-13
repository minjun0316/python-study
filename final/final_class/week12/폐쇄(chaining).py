class Chaining:
    class SNode:
        def __init__(self, data):
            self.data = data
            self.link = None

    def __init__(self, n:int):
        self.__table = [None] * n

    def __Hash(self, num):
        return num % len(self.__table)

    def insert(self, num):
        slot = self.__Hash(num)
        node = Chaining.SNode(num)
        if self.__table[slot] is None:
            self.__table[slot] = node
            return slot
        else:
            t = self.__table[slot]
            while t.link:
                t = t.link
            t.link = node
            return slot

    def delete(self, num):
        slot = self.__Hash(num)
        t = self.__table[slot]
        p = None
        while t:
            if t.data == num:
                if p is None:
                    self.__table[slot] = t.link
                else:
                    p.link = t.link
                return slot
            p = t
            t = t.link
        return None

    def search(self, num):
        slot = self.__Hash(num)
        t = self.__table[slot]
        while t:
            if t.data == num:
                return num
            t = t.link
        return None

    def output(self):
        for i in range(len(self.__table)):
            print(f'{i}:', end=' ')
            t = self.__table[i]
            while t:
                print(f'{t.data} ->', end=' ')
                t = t.link
            print('None')

if __name__ == '__main__':
    import os		# system
    import sys  	# exit

    h = Chaining(13)
    while (True):
        os.system('cls')
        print('\n ### 해시 테이블 ###')
        print('1) 데이터 삽입')
        print('2) 데이터 삭제')
        print('3) 데이터 검색')
        print('4) 전체 출력')
        print('5) 프로그램 종료\n')
        choice = int(input('메뉴 선택: '))

        match choice:
            case 1:
                while True:
                    num = int(input('임의의 정수 입력(종료: 0): '))
                    if num == 0: break
                    h.insert(num)
            case 2:
                while True:
                    num = int(input('임의의 정수 입력(종료: 0): '))
                    if num == 0: break
                    h.delete(num)
            case 3:
                while True:
                    num = int(input('임의의 정수 입력(종료: 0): '))
                    if num == 0: break
                    searched = h.search(num)
                    if searched: print(f'검색된 데이터: {searched}')
                    else: print(f'데이터가 존재하지 않습니다.')
            case 4: h.output()
            case 5:
                sys.exit("\n프로그램 종료!!!")
            case _: print('\n잘못 선택 하셨습니다. \n')
        os.system('pause')