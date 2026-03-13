#후위 표기법 변환
def isOperator(op: str) -> bool:
    return op in '+-*/'

def precedence(op: str) -> int:
    if op == '(': return 0
    elif op in '+-':
        return 1
    elif op in '*/':
        return 2
    else: return 3

def InfixToPostfix(infix: str) -> list:
    s = []

    for op in '()*/+-':
        infix = infix.replace(op, f' {op} ')
    infix = infix.split()

    postfix = []
    for ch in infix:
        if ch == '(':
            s.append(ch)
        elif ch == ')':
            while s[-1] != '(':
                postfix.append(s.pop())
            s.pop()
        elif isOperator(ch):
            while len(s) and precedence(s[-1]) >= precedence(ch):
                postfix.append(s.pop())
            s.append(ch)
        elif ch.isdigit(): postfix.append(ch)
        elif ch == ' ': continue
        else:
            print('잘못된 수식!!!')
            return
        
    while s:
        postfix.append(s.pop())
    return postfix

#후위 표기법 연산
def evalPostfix(postfix:list):
    s = []
    for ch in postfix:
        if isOperator(ch):
            right = s.pop()
            left = s.pop()
            if ch == '*': res = left*right
            elif ch == '/': res = left/right
            elif ch == '+': res = left+right
            elif ch == '-': res = left-right
            else:
                print('잘못된 연산자입니다.')
            s.append(res)
        else:
            s.append(int(ch))
    return s[-1]

if __name__ == '__main__':
    infix = input('수식 입력: ')
    postfix = InfixToPostfix(infix)
    print(f'후위표기법 반환: {postfix}')
    res = evalPostfix(postfix)
    print(f'연산결과: {res}')