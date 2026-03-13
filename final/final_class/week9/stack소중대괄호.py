def testPair(exp: str):
    s = []
    for ch in exp:
        if ch in '({[':              # 여는 괄호는 push
            s.append(ch)

        elif ch in ')}]':            # 닫는 괄호는 pop해서 비교
            if not s:                # 스택이 비어 있으면 짝이 없음
                return False
            top = s.pop()
            if (ch == ')' and top != '(') or \
                (ch == '}' and top != '{') or \
                (ch == ']' and top != '['):
                return False

    return not s  # 스택이 비어 있으면 모든 괄호가 짝을 이룸


import sys
print('수식 입력: ', end='')
s = sys.stdin.readline().strip()   # 개행 제거
res = testPair(s)

if res:
    print('식의 괄호 쌍이 맞습니다.')
else:
    print('수식의 괄호 쌍이 틀립니다.')