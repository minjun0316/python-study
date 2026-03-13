def insertion_srot(tList):
    for i in range(1, len(tList)):
        key = tList[i]
        j = i-1
        while j>=0 and key<tList[j]:
            tList[j+1]=tList[j]
            j-=1
        tList[j+1]=key