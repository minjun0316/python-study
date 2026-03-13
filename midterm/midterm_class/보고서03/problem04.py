class LinkedQueue:
    class SNode:
        def __init__(self, data, link=None):
            self.data = data
            self.link = link
    def __init__(self):
        self.__front = None
        self.__rear = None
        self.__count = 0
    def __del__(self):
        old = self.__front
        self.__front = old.link
        del old
        self.__rear = None
        self.__count = 0
    def empty(self):
        return self.__front == None
    def size(self):
        return self.__count
    def push(self, data):
        newNode = self.SNode(data)
        if self.empty():
            self.__front = newNode
            self.__rear = newNode
        else:
            self.__rear.link = newNode
            self.__rear = newNode
        self.__count += 1
    def pop(self):
        if self.empty():
            return
        old = self.__front
        self.__front = old.link
        del old
        self.__count -= 1
    def front(self):
        return self.__front.data
    def back(self):
        return self.__rear.data
    def printQueue(self):
        n = self.__front
        print('[ ', end='')
        while n:
            print(n.data, end=' ')
            n = n.link
        print(']')
    
if __name__ == '__main__':
    s = LinkedQueue()
    while True:
        print()
        print('### 큐 구현: 단순연결리스트 ###')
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
                print(f'삭제된 데이터: {s.front()}')
                s.pop()
            case 3:
                print(f'         ##### 입력된 데이터 #####')
                s.printQueue()
            case 4:
                break
