class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        lists=[]
        res=[]
        nums=sorted(nums)
        def dfs(i):
            if i>=len(nums):
                res.append(lists.copy())
                return
            lists.append(nums[i])
            dfs(i+1)
            j=1
            lists.pop()
            while i+j<len(nums) and nums[i+j]==nums[i]:
                j+=1
            dfs(i+j)
            
        dfs(0)
        return res
            