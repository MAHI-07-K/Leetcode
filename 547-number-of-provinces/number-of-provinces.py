class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        visited=set()
        res=0
        def dfs(i:int,isConnected: List[List[int]]):
            if i in visited:
                return 
            visited.add(i)
            for j in range(len(isConnected[i])):
                if j not in visited and isConnected[i][j]:
                    dfs(j,isConnected)
                    visited.add(j)
            
        for i in range(len(isConnected)):
            if i not in visited:
                dfs(i,isConnected)
                res+=1

        return res