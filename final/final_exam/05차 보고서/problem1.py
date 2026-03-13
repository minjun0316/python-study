# 그래프 클래스 (인접 리스트)
class GraphType:
    class GNode:
        def __init__(self, vertex: int, weight=0):
            self.vertex = vertex      # 정점
            self.weight = weight      # 가중치 (사용 안 해도 유지)
            self.link = None          # 다음 노드

    def __init__(self, vertex: int):
        self.__nVertex = vertex
        self.__adjList = [None for _ in range(vertex)]

    # 간선 추가 (무방향 그래프)
    def insertEdge(self, row: int, col: int, weight=0) -> None:
        if row >= self.__nVertex or col >= self.__nVertex:
            return

        # row → col
        node = self.GNode(col, weight)
        node.link = self.__adjList[row]
        self.__adjList[row] = node

        # col → row
        node = self.GNode(row, weight)
        node.link = self.__adjList[col]
        self.__adjList[col] = node

    # 인접 리스트 출력
    def printAdjList(self) -> None:
        for i in range(self.__nVertex):
            print(f"정점 {chr(i+65)} :", end=" ")
            p = self.__adjList[i]
            while p:
                print(f"{chr(p.vertex+65)} →", end=" ")
                p = p.link
            print("NULL")

    # DFS (인접 리스트, 반복문)
    def DFSAdjList(self, vertex: int) -> None:
        visited = [False] * self.__nVertex
        stack = []

        stack.append(vertex)

        print("DFS 방문 순서 :", end=" ")

        while stack:
            v = stack.pop()
            if not visited[v]:
                visited[v] = True
                print(chr(v + 65), end=" ")

                # 인접 정점 스택에 삽입
                p = self.__adjList[v]
                temp = []
                while p:
                    if not visited[p.vertex]:
                        temp.append(p.vertex)
                    p = p.link

                # 알파벳 순서 유지
                for x in reversed(sorted(temp)):
                    stack.append(x)
        print()

    # BFS (인접 리스트)
    def BFSAdjList(self, vertex: int) -> None:
        visited = [False] * self.__nVertex
        queue = []

        visited[vertex] = True
        queue.append(vertex)

        print("BFS 방문 순서 :", end=" ")

        while queue:
            v = queue.pop(0)
            print(chr(v + 65), end=" ")

            p = self.__adjList[v]
            temp = []
            while p:
                if not visited[p.vertex]:
                    visited[p.vertex] = True
                    temp.append(p.vertex)
                p = p.link

            for x in sorted(temp):
                queue.append(x)
        print()

g = GraphType(7)
g.insertEdge(0, 1) 
g.insertEdge(0, 2) 
g.insertEdge(1, 3) 
g.insertEdge(1, 4)
g.insertEdge(2, 4) 
g.insertEdge(3, 6)  
g.insertEdge(4, 6)
g.insertEdge(5, 6) 

print("##### 그래프(G9): 인접 리스트 #####")
g.printAdjList()
print("\n##### 그래프(G9): 깊이 우선 탐색(DFS) #####")
g.DFSAdjList(0)
print("\n##### 그래프(G9): 너비 우선 탐색(BFS) #####")
g.BFSAdjList(0)