class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board=[]
        res=[]
        for i in range(n):
            board.append(n*["."])
        colset={}
        posdiagonal={}
        negdiagonal={}
        def dfs(board,i,j):
            if i>=n:
                for k in range(n):
                    board[k]="".join(board[k])
                res.append(board.copy())
                for k in range(n):
                    board[k]=list(board[k])
                return
            if j not in colset and i-j not in posdiagonal and i+j not in negdiagonal:
                board[i][j]="Q"
                colset[j]=j
                posdiagonal[i-j]=i-j
                negdiagonal[i+j]=i+j
                dfs(board,i+1,0)
                board[i][j]="."
                del colset[j]
                del posdiagonal[i-j]
                del negdiagonal[i+j]
                if j+1<n:
                    dfs(board,i,j+1)
                return
            else:
                if j+1<n:
                    dfs(board,i,j+1)
                return 
            
        dfs(board,0,0)
        return res