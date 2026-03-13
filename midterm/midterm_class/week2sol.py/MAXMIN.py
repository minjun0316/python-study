def MAXMIN(sList):
    max = sList[0]
    min = sList[0]
    for a in sList:
        if(a>max):
            max = a
        elif(a<min):
            min = a
    return max, min


print('임의의 정수를 입력하세요')
a=0
rList=[]
while True:
    rList.append(input('sList[{a}]: '))
    if(rList[a]=='end'): 
        rList.pop()
        break
    a +=1

res = MAXMIN(rList)

print(f'최댓값: {res[0]}, 최솟값: {res[1]}')