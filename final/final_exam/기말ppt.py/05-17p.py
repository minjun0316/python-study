#문자열 역순 출력
s = []
tstr = input('문자열 입력: ')
for ch in tstr:
    s.append(ch)
print('문자열 역순 출력: ', end='')
while len(s):
    print(s.pop(), end='')