#프로그래머스 - 고득점 알고리즘 kit - 동적계획법 - 정수 삼각형
def solution(triangle):
    # triangle 자체를 dp 배열처럼 사용 (메모리 절약)
    n = len(triangle)

    for i in range(1, n):
        for j in range(i+1):
            if j == 0:
                # 왼쪽 끝
                triangle[i][j] += triangle[i-1][0]
            elif j == i:
                # 오른쪽 끝
                triangle[i][j] += triangle[i-1][j-1]
            else:
                # 중간
                triangle[i][j] += max(triangle[i-1][j-1], triangle[i-1][j])

    return max(triangle[-1])

print(solution([[7], [3, 8], [8, 1, 0], [2, 7, 4, 4], [4, 5, 2, 6, 5]]))