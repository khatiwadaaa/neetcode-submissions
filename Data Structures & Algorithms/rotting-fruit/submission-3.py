class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        def add(i,j):
            if i<0 or i==len(grid) or j<0 or j==len(grid[0]) or (i,j) in visit or grid[i][j]==0:
                return
            visit.add((i,j))
            queue.append([i,j])
        queue=deque()
        visit=set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==2:
                    queue.append([i,j])
                    visit.add((i,j))
                    
        time=0
        highest=-1
        while queue:
            for i in range(len(queue)):
                r,c=queue.popleft()
                highest=max(highest,time)
                add(r-1,c)
                add(r+1,c)
                add(r,c-1)
                add(r,c+1)
            time+=1
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1 and (i,j) not in visit:
                    return -1
       
        return max(0, highest)  
      
        
        