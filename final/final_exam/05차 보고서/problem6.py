#프로그래머스 - 고득점 알고리즘 kit - 탐욕법 - 큰 수 만들기
def solution(number, k):
    stack = []

    for digit in number:
        # 현재 숫자가 더 크면 계속 pop 해서 뒤 숫자를 키움
        while k > 0 and stack and stack[-1] < digit:
            stack.pop()
            k -= 1
        
        stack.append(digit)

    # 아직 k가 남아있다면 뒤에서 제거
    if k > 0:
        stack = stack[:-k]

    return ''.join(stack)