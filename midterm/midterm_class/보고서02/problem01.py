import time
#재귀적 용법 피보나치 수열은 fiboRecursive로 구현
def fiboRecursive(num):
    if num==1 or num==2:
        return 1
    else:
        return fiboRecursive(num-1)+fiboRecursive(num-2)
    
#비재귀적 용법 피보나치 수열은 fiboIterative로 구현
def fiboIterative(num):
    if num==1 or num==2:
        return 1
    first, second = 1, 1
    for i in range(3, num+1):
        temp = first+second
        first, second = second, temp
    return second

print('### 재귀적 용법 피보나치 수열 구하기 ###')
numR = int(input('몇 번째 수열까지 출력할까요? '))
start = time.time()
for i in range(1, numR+1):
    if i%5:
        print(f'{fiboRecursive(i):8}', end=' ')
    else:
        print(f'{fiboRecursive(i):8}')
timeRecur = time.time()-start
print()
print(f'수행시간: {timeRecur}초\n')

print('### 비재귀적 용법 피보나치 수열 구하기 ###')
numI = int(input('몇 번째 수열까지 출력할까요? '))
start = time.time()
for i in range(1, numI+1):
    if i%5:
        print(f'{fiboIterative(i):8}', end=' ')
    else:
        print(f'{fiboIterative(i):8}')
timeIter = time.time()-start
print()
print(f'수행시간: {timeIter}초\n')

print('### 성능 비교 ###')
if timeIter < timeRecur:
    print(f'비재귀적 용법이{timeRecur - timeIter}초 만큼 빠릅니다.')
elif timeIter > timeRecur:
    print(f'비재귀적 용법이{timeIter - timeRecur}초 만큼 빠릅니다.')
else:
    print('재귀적용법과 비재귀적 용법의 시간이 동일합니다.')