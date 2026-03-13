num = input('정수를 입력하시오: ')
answer = 1
try:
    if int(num)<0:
        raise Exception('음수는 허용되지 않습니다.')
    else:
        for i in range(1, int(num)+1):
            answer *= i
except ValueError:
    print('정수를 입력해야 합니다.')
except Exception as e:
    print(e)
else:
    print(answer)