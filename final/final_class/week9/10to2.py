s = []
num = int(input('십진수 입력: '))
while num:
    s.append(num%2)
    num //= 2
while s:
    print(s.pop(), end='')
