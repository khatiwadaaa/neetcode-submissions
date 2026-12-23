class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        lists=[]
        mydict={}
        for i in nums:
            mydict[i]=i
        reserved=mydict[nums[0]]
        def dfs(j):
            if j>=len(nums):
                res.append(lists.copy())
                reserved=mydict[nums[j-1]]
                return
            for k in range(len(nums)):
                if mydict[nums[k]]!="#":
                    lists.append(mydict[nums[k]])
                    mydict[nums[k]]="#"
                    dfs(j+1)
                    mydict[nums[k]]=nums[k]
                    lists.pop()
        dfs(0)
        return res
        
            
            
            