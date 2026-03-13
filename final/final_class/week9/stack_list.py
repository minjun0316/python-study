class LinkedStack:
    class SNode:
        def __init__(self, data, link=None):
            self.data = data
            self.link = link
    def __init__(self):
        self.__top = None
        self.__count = 0
    def __del__(self):
        while self.__top:
            old = self.__top
            self.__top = old.link
            del old
        self.__count = 0
    def empty(self):
        return self.__top == None
    def size(self):
        return self.__count
    def push(self, num):
        newNode = self.SNode(num, self.__top)
        self.__top = newNode
        self.__count += 1
    def pop(self):
        if self.empty():
            return '삭제할 데이터가 없습니다.'
        old = self.__top
        self.__top = old.link
        temp = old.data
        del old
        self.__count -= 1
        return temp
    def top(self):
        if self.empty():
            return '데이터가 없습니다.'
        return self.__top.data
    def printStack(self):
        s = self.__top
        print('[ ', end='')
        while s:
            print(s.data, end=' ')
            s = s.link
        print(']')
    
if __name__ == '__main__':
    s = LinkedStack()
    while True:
        print()
        print('### 스택 구현: 단순연결리스트 ###')
        print('1) 데이터 삽입: push')
        print('2) 데이터 삭제: pop')
        print('3) 전체 출력')
        print('4) 프로그램 종료')
        print()

        menu = int(input('메뉴 선택: '))
        print()
        match menu:
            case 1:
                while True:
                    a = int(input('삽입할 데이터 입력(종료: 0): '))
                    if a == 0:
                        break
                    s.push(a)
            case 2:
                print(f'삭제된 데이터: {s.pop()}')
            case 3:
                print(f'         ##### 입력된 데이터 #####')
                s.printStack()
            case 4:
                break