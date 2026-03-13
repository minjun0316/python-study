#프로그래머스 - 고득점 알고리즘 kit - 스택/큐 - 프로세스
from collections import deque       #삽입 시간복잡도 O(1)

def solution(priorities, location):
    q = deque([(p, idx) for idx, p in enumerate(priorities)])  # priority의 idx (문자와 같은 역할)와 우선순위를 q에 튜플 형태로 저장
    order = 0       #순서는 0부터 시작
    
    while q:
        p, idx = q.popleft()
        if q and p < max(q, key = lambda x:x[0])[0]:      #lambda를 이용해 현재 idx의 우선순위와 전체 큐의 우선순위 비교, popleft로 q가 비어있을 수 있으니 빈큐 확인
            q.append((p, idx))
        else:
            order += 1
            if idx == location:
                return order