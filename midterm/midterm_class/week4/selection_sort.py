def selection_sort(arr):
    n = len(arr)
    for i in range(n-1):                # 0번째부터 n-2번째까지
        min_index = i                   # 현재 구간의 첫 원소를 최소라고 가정
        for j in range(i+1, n):         # i 이후 원소들과 비교
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]  # 교환
    return arr


# 실행 예시
nums = [64, 25, 12, 22, 11]
print(selection_sort(nums))  # [11, 12, 22, 25, 64]