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
            while s and s[-1] != '(':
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

def evalPostfix(postfix: str) -> int:
    s = []
    for ch in postfix:
        if ch.isdigit():
            s.append(int(ch))
        elif isOperator(ch):
            op2 = s.pop()
            op1 = s.pop()
            if ch == '+': s.append(op1 + op2)
            elif ch == '-': s.append(op1 - op2)
            elif ch == '*': s.append(op1 * op2)
            elif ch == '/': s.append(op1 / op2)
            else:
                print('잘못된 수식!!!')
                return
    return s.pop()

if __name__ == '__main__':
    infix = input('수식 입력: ')
    postfix = InfixToPostfix(infix)
    print(f'후위표기법 반환: {postfix}')
    res = evalPostfix(postfix)
    print(f'연산결과: {res}')