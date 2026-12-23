class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l=0
        r=k-1
        output=[]
        maxnum=-10001
        while r<len(nums):
            for i in range(l,r+1):
                if nums[i]>maxnum:
                    maxnum=nums[i]
            r+=1
            l+=1
            output.append(maxnum)
            maxnum=-10001
        return (output)