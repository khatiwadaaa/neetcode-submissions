class Node:
    def __init__(self,node):
        self.node=node
        self.time=[]
        self.neighbour=[]
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        mydict={}
        vals=[float("inf")]*(n+1)
        maxi=float("-inf")
        q=deque()
        for i in range(1,n+1):
            mydict[i]=Node(i)
        for i in times:
            mydict[i[0]].time.append(i[2])
            mydict[i[0]].neighbour.append(mydict[i[1]])
        q.append(mydict[k])
        vals[k]=0
        for i in range(n-1):
            for i in range(len(q)):
                s=q.popleft()
                for j in range(len(s.neighbour)):
                    
                    if vals[s.neighbour[j].node]>s.time[j]+vals[s.node]:
                        vals[s.neighbour[j].node]=s.time[j]+vals[s.node]
                        q.append(s.neighbour[j])
                    
            
        for i in range(1,n+1):
            if vals[i]==float("inf"):
                return -1
            else:
                if vals[i]>maxi:
                    maxi=vals[i]
        return maxi