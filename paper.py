def solution(n, vertex):
    adj = [[] for _ in range(n+1)]
    for v1, v2 in vertex:
        adj[v1].append(v2)
        adj[v2].append(v1)
    visited = [0 for _ in range(n+1)]
    visited[1] = 1
    q = [1]
    while q:
        cur = q.pop(0)
        for ver in adj[cur]:
            if not visited[ver]:
                visited[ver] = visited[cur] + 1
                q.append(ver)
    return visited.count(max(visited))

print(solution(6, [[3, 6], [4, 3], [3, 2], [1, 3], [1, 2], [2, 4], [5, 2]]))