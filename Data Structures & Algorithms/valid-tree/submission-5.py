class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        queue=deque()
        visit=set()
        queuedic={}
        mydict={i:[] for i in range(n)}
        for i,j in edges:
            if i==j:
                return False
            mydict[i].append(j)
            mydict[j].append(i)
        visit.add(0)
        queue.append(0)
        queuedic[0]=1
        for i in range(len(mydict[0])):
            visit.add(mydict[queue[0]][i])
            queue.append(mydict[0][i])
            queuedic[mydict[0][i]]=1
        s=queue.popleft()
        del queuedic[s]

        while queue:
            for j in range(len(mydict[queue[0]])):
                if mydict[queue[0]][j] not in visit: 
                    visit.add(mydict[queue[0]][j])
                    queue.append(mydict[queue[0]][j])
                    queuedic[mydict[queue[0]][j]]=1

                else:
                    if mydict[queue[0]][j] in queuedic:
                        return False
            s=queue.popleft()   
            del queuedic[s]
        if len(visit)!=n:
            return False
        return True
            
            
            