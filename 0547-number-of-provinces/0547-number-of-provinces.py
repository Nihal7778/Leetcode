class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)

        visited = [0]*n
        count = 0


        def dfs(node):
            visited[node]=1

            for nei in range(n):
                if isConnected[node][nei]==1 and visited[nei]==0:
                    dfs(nei)


        for i in range(n):
            if visited[i]==0:
                count+=1
                dfs(i)

        return count



        