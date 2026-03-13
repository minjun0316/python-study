#list로 스택 입력, 프린트하기
s = []
while True:
    num = int(input('임의의 정수 입력(종료: 0): '))
    if num == 0:
        break
    s.append(num)
print(f'stack is empty: {len(s) == 0}')
print(f'stack size    : {len(s)}')
while len(s):
    print(f'top element: {s.pop()}')