#백준 2504 괄호의 값
def solve(exp):
    s = []
    temp = 1
    res = 0
    for i, ch in enumerate(exp):
        if ch == '(':
            temp *= 2
            s.append(ch)
        elif ch == '[':
            temp *= 3
            s.append(ch)
        elif ch == ')':
            if not s or s[-1] != '(':
                return 0
            if exp[i-1] == '(':
                res += temp
            s.pop() #')' 이전에 '['일 수가 없음
            temp //= 2
        elif ch == ']':
            if not s or s[-1] != '[':
                return 0
            if exp[i-1] == '[':
                res += temp
            s.pop()
            temp //= 3
    if s:           #모든 동작이 끝난 뒤에 stack에 아무것도 없어야 함.
        return 0 
    return res

exp = input()
print(solve(exp))