import random

num = int(input("로또 복권을 몇 장 구입 하실래요?"))

table = []

for i in range(num):
    lotto = []
    while len(lotto) < 7:
        a = random.randint(1, 45)
        if a not in lotto:
            lotto.append(a)
    lotto.sort()
    table.append(lotto)

for i in range(len(table)):
    print(table[i])
