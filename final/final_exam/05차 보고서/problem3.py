#프로그래머스 - 고득점 알고리즘 kit - 그래프 - 가장 먼 노드
def solution(n, edge):
    adj = [[] for _ in range(n+1)]
    for v1, v2 in edge:
        adj[v1].append(v2)
        adj[v2].append(v1)

    Visited = [0 for _ in range(n+1)]
    Visited[1] = 1
    q = [1]
    while q:
        cur = q.pop(0)
        for vertex in adj[cur]:
            if not Visited[vertex]:
                Visited[vertex] = Visited[cur] + 1
                q.append(vertex)
    return Visited.count(max(Visited))

print(solution(6, [[3, 6], [4, 3], [3, 2], [1, 3], [1, 2], [2, 4], [5, 2]]))