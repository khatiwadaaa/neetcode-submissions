class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def DFS(x,y,i):
            char=board[x][y]
            if board[x][y]!=word[i]:
                return
            if i==len(word)-1 and word[i]==board[x][y]:
                return True
            board[x][y]="#"
            found=False
            
            if x>0:
                found=found or DFS(x-1,y,i+1)
            if x+1<len(board):
                found=found or DFS(x+1,y,i+1)
            if y>0:
                found=found or DFS(x,y-1,i+1)
            if y+1<len(board[0]):
                found=found or DFS(x,y+1,i+1)
            board[x][y]=char
            return found
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]==word[0]:
                    if DFS(i,j,0)==True:
                        return True
        return False
        