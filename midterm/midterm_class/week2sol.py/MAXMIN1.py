def MAXMIN(list):
    max = list[0]
    min = list[0]
    for a in list:
        if a > max: max = a
        if a < min: min = a
    return max, min

print('임의의 정수를 입력하세요...')
sList = []
a=0
while True:
    sList.append(input(f'sList[{a}]: '))
    if sList[a] == 'end':
        sList.pop()
        break
    a += 1

MAX = MAXMIN(sList)[0]
MIN = MAXMIN(sList)[1]
print(f'최댓값: {MAX}, 최솟값: {MIN}')