class Solution:
    def search(self, nums: List[int], target: int) -> int:

        top=0
        bottom=len(nums)-1
        mid=(top+bottom)//2
        while top<bottom:
            mid=(top+bottom)//2
            if nums[mid]>nums[bottom]:
                top=mid+1
            else:
                bottom=mid

        pivot=top
        if target>=nums[pivot] and target<=nums[-1]:
            top=pivot
            bottom=len(nums)-1
        else:
            top=0
            bottom=pivot-1

        while top<=bottom:
            mid=(top+bottom)//2
            if nums[mid]==target:
                return mid
            if nums[mid]<target:
                    top=mid+1
            else:
                bottom=mid-1
     
        return -1