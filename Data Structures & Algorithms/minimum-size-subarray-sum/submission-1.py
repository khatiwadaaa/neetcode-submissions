class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l,r=0,0
        count=float("inf")
        while r<len(nums):
            if sum(nums[l:r+1])<target:
                r+=1
            elif sum(nums[l:r+1])>=target:
                if count>(r-l+1):
                    count=r-l+1
                l+=1
        if count==float("inf"):
            return 0
        return count