class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        visited = [[True] * len(board[0]) for _ in range(len(board))]
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]==word[0]:
                    # print(i,j)
                    visited[i][j]=False
                    if dfs(board,visited,word,i,j,1):
                        
                        return True
                    visited[i][j]=True
                    # print()
        # print(visited)
        return False


def dfs(board:list[list[str]],visited:list[list[str]],word:str,i:int,j:int,x:int)->bool:
    if x==len(word):
        return True
    
    # print(i,j,word[x])
    if i-1>=0 and board[i-1][j]==word[x] and visited[i-1][j]:
        # print("Up",end=' ')
        visited[i-1][j]=False
        if dfs(board,visited,word,i-1,j,x+1):

            return True
        visited[i-1][j]=True
    
    if i+1<len(board) and board[i+1][j]==word[x] and visited[i+1][j]:
        # print("down",end=' ')
        visited[i+1][j]=False
        if dfs(board,visited,word,i+1,j,x+1):
            return True
        visited[i+1][j]=True
    
    if j-1>=0 and board[i][j-1]==word[x] and visited[i][j-1]:
        # print("left",end=' ')
        visited[i][j-1]=False
        if dfs(board,visited,word,i,j-1,x+1):
            return True
        visited[i][j-1]=True

    if j+1<len(board[0]) and board[i][j+1]==word[x] and visited[i][j+1]:
        visited[i][j+1]=False
        # print("right",end=' ')
        if dfs(board,visited,word,i,j+1,x+1):
            return True
        visited[i][j+1]=True
    return False