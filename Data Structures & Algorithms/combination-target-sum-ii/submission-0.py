class Solution:
    def __init__(self):
        self.total=0
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        lists=[]
        res=[]
        candidates=sorted(candidates)
        i=0
        def dfs(i):
            if self.total>target:
                return
            if self.total==target:
                res.append(lists.copy())
                return
            if i>=len(candidates):
                return
            lists.append(candidates[i])
            self.total+=candidates[i]
            dfs(i+1)
            lists.pop()
            self.total-=candidates[i]
            j=1
            while i+j<len(candidates) and candidates[i]==candidates[i+j]:
                j+=1
            dfs(i+j)
        dfs(0)
        return res