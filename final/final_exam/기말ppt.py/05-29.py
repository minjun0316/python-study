#스택 구현 순차 자료구조
class ArrayStack:
    def __init__(self):
        self.__stack = []
    def __del__(self):
        self.__stack.clear()
    def empty(self):
        return len(self.__stack) == 0         #주의 self.__stack 은 리스트가 비어있어도 절대 None이 아님
    def size(self):
        return len(self.__stack)
    def push(self, data):
        self.__stack.append(data)
    def pop(self):
        return self.__stack.pop()              #마지막에 넣은 값이 나와야 함.
    def top(self):
        return self.__stack[-1]
    def printStack(self):
        if self.empty():
            print('입력된 데이터가 없습니다!!!')
            return
        print('\n Stack [', end = ' ')
        for i in range(len(self.__stack)-1, -1, -1):
            print(self.__stack[i], end=' ')
        print(']\n')

if __name__ == '__main__':
    import os		# system
    import sys  	# exit

    s = ArrayStack()
    while True:
        os.system('cls')
        print('\n ### 스택 구현: 1차원 배열 ###')
        print('1) 데이터 삽입: push')
        print('2) 데이터 삭제: pop')
        print('3) 전체 출력')
        print('4) 프로그램 종료\n')
        print('메뉴 선택: ', end='')
        choice = int(input())

        match choice:
            case 1:
                while True:
                    num = int(input('삽입 할 데이터 입력(종료: 0): '))
                    if num == 0:
                        break
                    s.push(num)
            case 2:
                if not s.empty():
                    print(f'\n삭제 된 데이터: {s.top()}')
                    s.pop()
            case 3:
                s.printStack()
            case 4:
                sys.exit("\n프로그램 종료!!!")
            case _: print('\n잘못 선택 하셨습니다. \n')
        os.system('pause')