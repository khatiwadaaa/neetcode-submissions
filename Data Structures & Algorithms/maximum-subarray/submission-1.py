class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        maximum=nums[len(nums)-1]
        for i in range(len(nums)-2,-1,-1):
            nums[i]=max(nums[i],nums[i]+nums[i+1])
            if nums[i]>maximum:
                maximum=nums[i]
        
        return maximum        