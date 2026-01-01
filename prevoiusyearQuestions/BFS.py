from collections import deque

class Solution:
    def shortestPath(self, n, edges):
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)   # undirected graph

        dist = [-1] * n
        queue = deque()

        queue.append(0)
        dist[0] = 0

        while queue:
            node = queue.popleft()

            for neighbour in graph[node]:
                if dist[neighbour] == -1:
                    dist[neighbour] = dist[node] + 1
                    queue.append(neighbour)

        return dist


obj = Solution()
edges = [(0,1),(0,2),(1,4),(3,4),(2,3),(0,5)]
print(obj.shortestPath(6, edges))
