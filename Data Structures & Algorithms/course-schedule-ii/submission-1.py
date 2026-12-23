class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        mydict={i:[] for i in range(numCourses)}
        visit=set()
        res=[]
        resset=set()
        for a, b in prerequisites:
            mydict[a].append(b)
        def dfs(i):
            if i in visit:
                return False
            if mydict[i]==[]:
                if i not in resset:
                    res.append(i)
                    resset.add(i)
                return True
            visit.add(i)
            for j in mydict[i]:
                if not dfs(j): return False
            visit.remove(i)
            mydict[i]=[]
            if i not in resset:
                res.append(i)
                resset.add(i)
            return True
        for i in range(numCourses):
            if dfs(i)==False:
                return []
        return res
                