import random

n = int(input('로또 복권을 몇 장 구입 하실래요? '))
for i in range(n):
    lotto = []
    while len(lotto) < 6:
        num = random.randint(1, 45)
        if num not in lotto:       
            lotto.append(num)
    lotto.sort()                              
    print(f"{lotto}")