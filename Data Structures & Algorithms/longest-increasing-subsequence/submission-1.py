class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp=[1]*(len(nums)+1)
        dp[len(nums)]=0
        for i in range(len(nums)-1,-1,-1):
            for j in range(0,len(nums)-i):
                if nums[i]<nums[i+j]:
                    dp[i]=max(dp[i],dp[i+j]+1)
        return max(i for i in dp)
        