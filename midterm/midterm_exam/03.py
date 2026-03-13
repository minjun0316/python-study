def fiboRe(N):
    if N == 1 or N == 2:
        return 1
    return fiboRe(N-1)+fiboRe(N-2)

def fiboIter(N):
    if N == 1 or N == 2:
        return 1
    first, second = 1, 1
    for i in range(N-2):
        temp = first + second
        second, first = temp, second
    return second

if __name__ == '__main__':
    import time
    print('### 피보나치 수열 구하기 ###')
    num = int(input('몇 번째 수열까지 출력할까요: '))

    print('재귀적 피보나치')
    startTime = time.time()
    for i in range(1, num+1):
        if i%5: print(f'{fiboRe(i):8}', end=' ')
        else: print(f'{fiboRe(i):8}')
    else: print(' ')
    finishTime = time.time()
    print(f'수행시간: {finishTime-startTime}초')

    print('비재귀적 피보나치')
    startTime = time.time()
    for i in range(1, num+1):
        if i%5: print(f'{fiboIter(i):8}', end=' ')
        else: print(f'{fiboIter(i):8}')
    else: print(' ')
    finishTime = time.time()
    print(f'수행시간: {finishTime-startTime}초')