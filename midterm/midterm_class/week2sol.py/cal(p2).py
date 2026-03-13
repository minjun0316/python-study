lst1 = input('첫 번째 문자열: ')
lst2 = input('두 번째 문자열: ')
op = input('연산자 + 또는 *')

try:
    if lst2 == "":
        raise Exception('빈 문자열은 허용되지 않습니다.')
    if op == '+':
        result = lst1+lst2
    elif op == '*':
        result = lst1*int(len(lst2))
    else:
        raise Exception('지원하지 않는 문자열 연산자입니다.')
    
except Exception as e:
    print(e)

else:
    print(result)
    








# 연산자가 + → 두 문자열을 이어붙인다.

# 연산자가 * → 문자열1을 문자열2의 길이만큼 반복한다.

# 다른 연산자가 들어오면 raise Exception("지원하지 않는 문자열 연산자입니다.") 발생.

# 두 번째 입력이 빈 문자열("")이면 raise Exception("빈 문자열은 허용되지 않습니다.") 발생.

# 예외가 발생하면 오류 메시지를 출력한다.