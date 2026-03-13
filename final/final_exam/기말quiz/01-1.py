#올바른 괄호 판단 (프로그래머스 스택/큐)
def solution(s):
    stack = []
    for ch in s:
        if ch == '(': stack.append(ch)
        else:
            if stack: stack.pop()
            else: return False
    return not stack

import sys
s = sys.stdin.readline()
print(solution(s))