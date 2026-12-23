class Trinode:
    def __init__(self):
        self.hashmap={}
        self.terminate=False
class Solution:
    def __init__(self):
        self.root=Trinode()
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        for i in words:
            temp=self.root
            for j in i:
                if j not in temp.hashmap:
                    temp.hashmap[j]=Trinode()
                temp=temp.hashmap[j]
            temp.terminate=True
        def DFS(root,board,row,col,path=""):
            char=board[row][col]
            if char not in root.hashmap:
                return
            board[row][col]="#"
            
            if char in root.hashmap:
                if root.hashmap[char].terminate:
                    root.hashmap[char].terminate=False
                    
                    if len(root.hashmap[char].hashmap)==0:
                        board[row][col]=char
                        output.append(path+char)
                        return
                    output.append(path+char)
                    
                if row>0 and board[row-1][col]!="#":
                    DFS(root.hashmap[char],board,row-1,col,path+char)
                    
                if row<len(board)-1 and board[row+1][col]!="#":
                    DFS(root.hashmap[char],board,row+1,col, path+char)
                    
                if col<len(board[row])-1 and board[row][col+1]!="#":
                    DFS(root.hashmap[char],board,row,col+1,path+char)
                    
                if col>0 and board[row][col-1]!="#":
                    DFS(root.hashmap[char],board,row,col-1,path+char)
                board[row][col]=char
            
        output=[]
        
        for k in range(len(board)):
            
            for l in range(len(board[k])):
                if board[k][l] in self.root.hashmap:
                    DFS(self.root,board,k,l)
        return output
            
        