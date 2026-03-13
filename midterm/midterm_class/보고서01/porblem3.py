telDict = {}
def telInput():
    print('[ 입력 모드 ]')
    while True:
        name = input('이름(입력 종료 : end): ')
        if name == 'end' or name == '':
            break
        tel = input('연락처: ')
        telDict[name] = tel

def telSearch():
    print('[ 검색 모드 ]')
    while True:
        name = input('이름(검색 종료: end): ')
        if name == 'end' or name == '': break
        if name in telDict: 
            print(f'{name}의 전화번호는 {telDict[name]}입니다.')

def telOutput():
    print('#### 전화번호부 ####')
    for all_tel in telDict.items():
        print(all_tel)

while True:
    print('#### 전화번호부 ####')
    print('1: 입력')
    print('2: 검색')
    print('3: 전체 출력')
    print('4: 프로그램 종료')
    menu = input('메뉴 선택: ')
    match(menu):
        case '1':
            telInput()
        case '2':
            telSearch()
        case '3':
            telOutput()
        case '4':
            break
print('프로그램 종료!!!')