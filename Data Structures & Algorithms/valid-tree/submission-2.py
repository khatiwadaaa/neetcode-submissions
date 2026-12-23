class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        queue=deque()
        visit=set()
        mydict={i:[] for i in range(n)}
        for i,j in edges:
            mydict[i].append(j)
            mydict[j].append(i)
        visit.add(0)
        queue.append(0)
        for i in range(len(mydict[0])):
            visit.add(mydict[queue[0]][i])
            queue.append(mydict[0][i])
        queue.popleft()
        while queue:
            for j in range(len(mydict[queue[0]])):
                if mydict[queue[0]][j] not in visit: 
                    visit.add(mydict[queue[0]][j])
                    queue.append(mydict[queue[0]][j])
                else:
                    if mydict[queue[0]][j] in queue:
                        return False
                
            queue.popleft()
        if len(visit)!=n:
            return False
        return True
            
            
            