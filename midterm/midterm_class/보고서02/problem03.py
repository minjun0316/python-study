#백준 10872, 27433: 계승 구하기
N = int(input())
res = 1
for i in range(2, N + 1):
    res *= i
print(res)