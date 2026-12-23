class Solution:
    def canJump(self, nums: List[int]) -> bool:
        dp=[False]*(len(nums)+1)
        dp[len(nums)]=True
        for i in range(len(nums)-1,-1,-1):
            if nums[i]+i>=len(nums)-1:
                dp[i]=True
            else:
                j=0
                while dp[j+i]!=True and j<nums[i]+1:
                    j+=1
                if dp[j+i]==True and j<nums[i]+1:
                    dp[i]=True
        return dp[0]