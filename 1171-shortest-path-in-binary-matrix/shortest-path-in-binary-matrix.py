class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0]==1:
            return -1
        res=-1
        visited=[[True]*len(grid[0]) for i in range(len(grid))]
        q=deque()
        res=1
        q.append([0,0])
        visited[0][0]=False
        while q:
            if [len(grid)-1,len(grid[0])-1] in q:
                    return res
            for i in range(len(q)):
                x,y=q.popleft()
                if x-1>=0 and y-1>=0 and not grid[x-1][y-1] and visited[x-1][y-1]: 
                        visited[x-1][y-1]=False
                        q.append([x-1,y-1])
                        
                if x-1>=0 and y+1<len(grid[0]) and not grid[x-1][y+1] and visited[x-1][y+1]: 
                        visited[x-1][y+1]=False
                        q.append([x-1,y+1])
                
                if x-1>=0  and not grid[x-1][y] and visited[x-1][y]: 
                        visited[x-1][y]=False
                        q.append([x-1,y])

                if x+1<len(grid) and y-1>=0 and not grid[x+1][y-1] and visited[x+1][y-1]: 
                        visited[x+1][y-1]=False
                        q.append([x+1,y-1])
                
                if x+1<len(grid) and y+1<len(grid[0]) and not grid[x+1][y+1] and visited[x+1][y+1]: 
                        visited[x+1][y+1]=False
                        q.append([x+1,y+1])
                
                if x+1<len(grid)  and not grid[x+1][y] and visited[x+1][y]: 
                        visited[x+1][y]=False
                        q.append([x+1,y])

                if y-1>=0 and not grid[x][y-1] and visited[x][y-1]:
                    visited[x][y-1]=False
                    q.append([x,y-1])

                if y+1<len(grid[0])and not grid[x][y+1] and visited[x][y+1]:
                    visited[x][y+1]=False
                    q.append([x,y+1])
                if [len(grid)-1,len(grid[0])-1] in q:
                    return res+1
            res+=1
        return -1