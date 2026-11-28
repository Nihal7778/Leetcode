class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        adj = [[] for _ in range(n)]

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)

        
        visited = [0]*n


        def dfs(node):
            if node == destination:
                return True

            visited[node] = 1


            for nei in adj[node]:
                if visited[nei]==0:
                    if dfs(nei):
                        return True


            return False

        return dfs(source)
        