def selectionSort(sList)-> None:
    for i in range(len(sList)-1): #i=0, 1, 2
        min_idx=i
        for j in range(i, len(sList)):
            if sList[min_idx]>sList[j]:
                min_idx = j
        sList[i], sList[min_idx] = sList[min_idx], sList[i]

