#https://school.programmers.co.kr/learn/courses/30/lessons/12909?language=python3 프로그래머스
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