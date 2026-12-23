class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        def add(i,j):
            if i<0 or i==len(grid) or j<0 or j==len(grid[0]) or (i,j) in visit or grid[i][j]==-1:
                return 
            else:
                queue.append([i,j])
                visit.add((i,j))
            
        queue=deque()
        visit=set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==0:
                    queue.append([i,j])
                    visit.add((i,j))
        dist=0
        while queue:
            for i in range(len(queue)):
                r,c=queue.popleft()
                grid[r][c]=dist
                add(r-1,c)
                add(r+1,c)
                add(r,c-1)
                add(r,c+1)
            dist+=1
            
            