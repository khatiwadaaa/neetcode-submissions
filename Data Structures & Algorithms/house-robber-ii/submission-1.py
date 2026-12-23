class Solution:
    def rob(self, nums: List[int]) -> int:
        maximum=len(nums)-2
        second=0
        nums2=nums.copy()
        for i in range(len(nums)-2,-1,-1):
            if i+1!=len(nums)-1 and i+1!=maximum:
                nums[i]+=nums[maximum]
                second=maximum
                maximum=i
            elif i+1==len(nums)-1:
                maximum=i
            else:
                if i+2==len(nums)-1:
                    if nums[i]>nums[maximum]:
                        second=maximum
                        maximum=i
                else:
                    nums[i]+=nums[second]
                    if nums[i]>nums[maximum]:
                        second=maximum
                        maximum=i
        maximum2=len(nums2)-1
        second2=0
        for i in range(len(nums2)-1,0,-1):
            if i+1!=len(nums2) and i+1!=maximum2:
                nums2[i]+=nums2[maximum2]
                second2=maximum2
                maximum2=i
            elif i+1==len(nums2):
                maximum2=i
            else:
                if i+2==len(nums2):
                    if nums2[i]>nums2[maximum2]:
                        second2=maximum2
                        maximum2=i
                else:
                    nums2[i]+=nums2[second2]
                    if nums2[i]>nums2[maximum2]:
                        second2=maximum2
                        maximum2=i
        return max(nums2[maximum2],nums[maximum])
        
                