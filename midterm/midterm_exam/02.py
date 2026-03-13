# 두 자연수의 최대 공약수 구하기
# 재귀적 용법 사용
def GCD(a, b): #이부분은 일단 암기
    if b == 0:
        return a
    return GCD(b, a%b) 

if __name__ == '__main__':
    print('두 정수를 입력하시오.')
    a = int(input('a: '))
    b = int(input('b: '))
    res = GCD(a, b)
    print(f'최대공약수(GCD): {res}')