class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        res=[]
        pacific=set()
        atlantic=set()
        def dfs(i,j,maxval,ocean):
            if (i,j) in ocean or i<0 or j<0 or i==len(heights) or j==len(heights[0]) or heights[i][j]<maxval:
                return
            ocean.add((i,j))
            prev=maxval
            maxval=heights[i][j]
            dfs(i-1,j,maxval,ocean)
            dfs(i+1,j,maxval,ocean)
            dfs(i,j-1,maxval,ocean)
            dfs(i,j+1,maxval,ocean)
            maxval=prev
        for i in range(len(heights[0])):
           
            maxval=heights[0][i]
            dfs(0,i,maxval,pacific)
        for i in range(len(heights)):
           
            maxval=heights[i][0]
            dfs(i,0,maxval,pacific)
        for j in range(len(heights)):
            
            maxval=heights[j][len(heights[0])-1]
            dfs(j,len(heights[0])-1,maxval,atlantic)
        for j in range(len(heights[0])):
            
            maxval=heights[len(heights)-1][j]
            dfs(len(heights)-1,j,maxval,atlantic)
        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if (i,j) in atlantic and (i,j) in pacific:
                    res.append([i,j])
        return res