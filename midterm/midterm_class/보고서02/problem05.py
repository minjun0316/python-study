#배열의 원소 교환하여 A의 최댓값 리턴 함수
def maxSum(A:list, B:list, K:int)->int:
    A.sort()
    B.sort(reverse = True)
    i = j = 0
    
    while i<K and A[i]<B[j] : #GPT 도움
        A[i], B[j] = B[j], A[i]
        i += 1
        j += 1
    return sum(A)

#실행단
A, B = [], []
N, K = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

if len(A) != N or len(B) != N:
    print(f'배열 길이를 {N}만큼 다시 입력하시오.')
else:
    print(maxSum(A, B, K))