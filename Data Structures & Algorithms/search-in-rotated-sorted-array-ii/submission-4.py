class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        start=0
        for i in range(len(nums)):
            if nums[i]==target:
                return True
            elif nums[i]>target:
                if i>0 and nums[i-1]<target:
                    return False
            if i>0 and nums[i-1]>nums[i]:
                start=i
                break
        if i==len(nums)-1:
            return False
        if target>=nums[0]:
            if start>0:
                r=start-1
            else:
                r=len(nums)-1
            l=0
        else:
            l=start
            r=len(nums)-1
        while l<=r:
            mid=(l+r)//2
            if nums[mid]==target:
                return True
            elif nums[mid]<target:
                l=mid+1
            else:
                r=mid-1
        return False