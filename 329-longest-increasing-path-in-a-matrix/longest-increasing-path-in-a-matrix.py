class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
       dp=[[-1]*len(matrix[0]) for _ in range(len(matrix))]
    #    visited=[[True]*len(matrix[0]) for _ in range(len(matrix))]
       res=0
       def dfs(i:int,j:int,dp:list[list[int]],matrix:list[list[int]])->int:
            if dp[i][j]!=-1:
                return dp[i][j]+1
            temp=0
            if i-1>=0  and  matrix[i][j]>matrix[i-1][j]:
                if dp[i-1][j]!=-1:
                    temp=max(temp,dp[i-1][j]+1)
                else:
                    # visited[i-1][j]= False
                    temp=max(temp,dfs(i-1,j,dp,matrix)+1)

            if i+1<len(matrix)  and matrix[i][j]>matrix[i+1][j]:
                if dp[i+1][j]!=-1:
                    temp=max(temp,dp[i+1][j]+1)
                else:
                    # visited[i+1][j]=False
                    temp=max(temp,dfs(i+1,j,dp,matrix)+1)

            if j-1>=0 and matrix[i][j]>matrix[i][j-1]:
                if dp[i][j-1]!=-1:
                    temp=max(temp,dp[i][j-1]+1)
                else:
                    # visited[i][j-1]=False
                    temp=max(temp,dfs(i,j-1,dp,matrix)+1)

            if j+1<len(matrix[0])  and matrix[i][j]>matrix[i][j+1]:
                if dp[i][j+1]!=-1:
                    temp=max(temp,dp[i][j+1]+1)
                else:
                    # visited[i][j+1]=False
                    temp=max(temp,dfs(i,j+1,dp,matrix)+1)
            dp[i][j]=temp
            return dp[i][j]
        
       for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if dp[i][j]==-1:
                res=max(res,dfs(i,j,dp,matrix)+1)
            else:
                res=max(res,dp[i][j]+1)
    #    print(dp)
       return res