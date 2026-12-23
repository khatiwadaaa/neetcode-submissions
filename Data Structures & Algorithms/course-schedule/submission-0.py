class Solution:
        
    def canFinish(self, numCourses: int, prerequisites:
        List[List[int]]) -> bool:
        mydict={i:[] for i in range(numCourses)}
        visit=set()
        for a, b in prerequisites:
            mydict[a].append(b)
        def dfs(crs):
            if crs in visit:
                return False
            if mydict[crs]==[]:
                return True
            visit.add(crs)
            
            for j in mydict[crs]:
                if not dfs(j): return False
            visit.remove(crs)
            mydict[crs]=[]
            return True
            
            
        for crs in range(numCourses):
            if not dfs(crs): return False
        return True