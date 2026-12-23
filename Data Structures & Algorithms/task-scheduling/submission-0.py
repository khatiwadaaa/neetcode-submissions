class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        queue=[]
        lists=[]
        mydict={}
        for i in tasks:
            if i not in mydict:
                mydict[i]=1
            else:
                mydict[i]+=1
        for i in mydict:
            lists.append(mydict[i])
        lists=[-s for s in lists]
        heapq.heapify(lists)
        t=0
        while lists or queue:
            t+=1
            if lists:
                x=heapq.heappop(lists)
                x+=1
                if x!=0:
                    queue.append([x,t+n])
            if queue and queue[0][1]==t:
                heapq.heappush(lists,queue[0][0])
                queue.pop(0)
            
        return t
                