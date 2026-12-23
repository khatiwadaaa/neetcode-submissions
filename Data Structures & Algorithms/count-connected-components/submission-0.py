class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count=0
        left=set()
        visit=set()
        mydict={i:[] for i in range(n)}
        for i in range(n):
            left.add(i)
        for i,j in edges:
            mydict[i].append(j)
            mydict[j].append(i)
        prev=-1
        def dfs(i,prev):
            if i in visit:
                return 
            visit.add(i)
            left.remove(i)
            for j in range(len(mydict[i])):
                prev=i
                dfs(mydict[i][j],prev)
            
        while left:
            count+=1
            dfs(next(iter(left)),prev)
        return count