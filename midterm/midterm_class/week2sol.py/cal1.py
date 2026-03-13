a, op, b = input('수식을 입력하세요(예: 10 + 20): ').split()
a = int(a)
b = int(b)
try:
    match(op):
        case '+':
            result = a+b
        case '-':
            result = a-b
        case '*':
            result = a*b
        case '/':
            result = a/b
        case _:
            raise Exception('지원하지 않는 연산자')
        
except ZeroDivisionError as e:
    print(f'오류: {e}')
except Exception as e:
    print(f'오류: {e}')
else:
    print(f'{a} {op} {b}')