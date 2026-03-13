def sortShell(A:list):
    interval = len(A)
    while interval > 0:
        interval = interval // 2
        for i in range(interval):
            insertShellSort(A, i, interval)
    
def insertShellSort(A:list, start, interval):
    for i in range(start+interval, len(A), interval):
        key = A[i]
        j = i - interval
        while j >= start and key<A[j]:
            A[j + interval]=A[j]
            j -= interval
        A[j + interval]=key