# 후위 표기법 변환과 수식 계산
def isOperator(op: str) -> bool:
    return op in '+-*/'

def precedence(op: str) -> int:
    if op == '(': return 0          #'('의 우선순위가 0인 이유는 '('다음에 다른 연산자가 왔을 때 pop하지 않기 위해서
    elif op in '+-':
        return 1
    elif op in '*/':
        return 2
    else: return 3

def InfixToPostfix(infix: str) -> list:
    s = []

    #문자열을 각 연산자를 기점으로 나누어 리스트에 담는 과정
    for op in '()*/+-':
        infix = infix.replace(op, f' {op} ')        #연산자가 나오면 앞뒤를 공백을 추가하여 대체
    infix = infix.split()

    postfix = []
    for ch in infix:                #정의 순서는 '(', ')', 연산자, 숫자, 공백 순으로
        if ch == '(':
            s.append(ch)
        elif ch == ')':
            while s[-1] != '(':         #마지막 원소가 '('인지 확인하는 것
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
        
    while s:                            #마지막에는 s를 모두 pop해서 postfix로
        postfix.append(s.pop())
    return postfix

#후위 표기식 연산 알고리즘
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