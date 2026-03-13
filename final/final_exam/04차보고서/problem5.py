#프로그래머스 - 고득점 알고리즘 kit - 힙 - 이중 우선 순위 큐
import heapq

def solution(operations):
    min_heap = []
    max_heap = []
    visited = [False] * 1000001  # 연산 수 최대 1,000,000에 대비
    idx = 0  # 값의 고유 ID

    for oper in operations:
        if oper[0] == "I":  # 삽입
            num = int(oper[2:])
            heapq.heappush(min_heap, (num, idx))        #최소힙 구조가 유지되도록 데이터 삽입
            heapq.heappush(max_heap, (-num, idx))       #최대힙 구조를 간접적으로 구현하기 위해 -추가
            visited[idx] = True
            idx += 1

        else:  # 삭제
            if oper == "D 1":             # 최댓값 삭제
                # max_heap에서 유효한 값만 찾기
                while max_heap and not visited[max_heap[0][1]]:     #idx가 Fasle인 값들을 제거하는 과정 (D-1의 min_heap에서 False로 된 값들)
                    heapq.heappop(max_heap)
                if max_heap:
                    _, id_ = heapq.heappop(max_heap)
                    visited[id_] = False

            elif oper == "D -1":          # 최솟값 삭제
                # min_heap에서 유효한 값만 찾기
                while min_heap and not visited[min_heap[0][1]]:
                    heapq.heappop(min_heap)
                if min_heap:
                    _, id_ = heapq.heappop(min_heap)
                    visited[id_] = False

    # 마지막에 힙 정리
    while max_heap and not visited[max_heap[0][1]]:
        heapq.heappop(max_heap)
    while min_heap and not visited[min_heap[0][1]]:
        heapq.heappop(min_heap)

    if not min_heap or not max_heap:
        return [0, 0]

    return [-max_heap[0][0], min_heap[0][0]]