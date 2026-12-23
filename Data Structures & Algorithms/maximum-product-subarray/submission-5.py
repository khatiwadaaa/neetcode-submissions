class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxi=1
        mini=1
        maximum=max(nums)
        for i in nums:
            if i==0:    
                maxi=1
                mini=1
                continue
            temp=maxi
            maxi=max(i*maxi,i*mini,i)
            mini=min(i*temp,i*mini,i)
            if maxi>maximum:
                maximum=maxi
        return maximum