def FibboRe(N):
    if N == 1 or N == 0:
        return 1
    return FibboRe(N-1) + FibboRe(N-2)
def FibboIter(N):
    first, second = 1, 1
    for i in range(N):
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
        if i%5: print(f'{FibboRe(i):8}', end=' ')
        else: print(f'{FibboRe(i):8}')
    else: print(' ')
    finishTime = time.time()
    print(f'수행시간: {finishTime-startTime}초')

    print('비재귀적 피보나치')
    startTime = time.time()
    for i in range(1, num+1):
        if i%5: print(f'{FibboIter(i):8}', end=' ')
        else: print(f'{FibboIter(i):8}')
    else: print(' ')
    finishTime = time.time()
    print(f'수행시간: {finishTime-startTime}초')