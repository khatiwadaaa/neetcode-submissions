class Solution:
    def search(self, nums: List[int], target: int) -> int:
        top=0
        bottom=len(nums)-1
        
        while top<=bottom:
            mid=(top+bottom)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                bottom=mid-1
            else:
                top=mid+1
                
        return -1