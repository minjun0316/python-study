#백준 10872 N!구하기
def Factorial(N):
    if N == 0:
        return 1
    return N*Factorial(N-1)
N = int(input())
res = Factorial(N)
print(res)