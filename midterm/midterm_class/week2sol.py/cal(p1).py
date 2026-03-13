str = []
while True:
    str.append(input('list에 추가할 값(끝내려면 end 입력): '))
    if str[-1] == 'end':
        break
str.pop()

try:
    idx = int(input('원하는 idx: '))
    if idx<0:
        raise Exception('음수 인덱스는 허용되지 않습니다.')
    res = str[idx]
except IndexError:
    print('리스트 범위를 벗어났습니다.')
except Exception as e:
    print(e)
else:
    print(res)
    print(str)

# 사용자에게 리스트 인덱스를 입력받는다.

# 해당 인덱스가 존재하지 않으면 IndexError를 처리하여 "리스트 범위를 벗어났습니다."를 출력한다.

# 음수 인덱스가 입력되면 raise Exception("음수 인덱스는 허용되지 않습니다.")를 발생시킨다.

# 예외 없이 정상 실행되면 선택된 원소를 출력한다.