class Solution:
    def __init__(self):
        self.total=0
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        subset=[]
        def dfs(i):
            if i>=len(nums):
                return
            if self.total>target:
                i+=1
                return
            if self.total==target:
                res.append(subset.copy())
                return
            subset.append(nums[i])
            self.total+=nums[i]
            dfs(i)
            subset.pop()
            self.total-=nums[i]
            dfs(i+1)
        dfs(0)
        return res