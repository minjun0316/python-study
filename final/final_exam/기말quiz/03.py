#후위 표기법 - 수식 계산
#2번문제 일부.
def isOperator(op: str) -> bool:
    return op in '+-*/'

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