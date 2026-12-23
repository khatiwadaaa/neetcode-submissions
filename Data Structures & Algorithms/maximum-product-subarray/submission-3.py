class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        memo={}
        def maxi(i,j,maximum):
            total=1
            if (i,j-1) in memo:
                total=memo[(i,j-1)]*nums[j]
                memo[(i,j)]=total
            else:
                total=1*nums[j]
                memo[(i,j)]=total
            if total>maximum:
                maximum=total
            return maximum 
            
            
        maximum=float("-inf")
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                maximum=max(maxi(i,j,maximum),maximum)
        return maximum