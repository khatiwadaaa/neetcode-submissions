class Solution:
    def rob(self, nums: List[int]) -> int:
        maximum=len(nums)-1
        second=0
        for i in range(len(nums)-1,-1,-1):
            if i+1!=len(nums) and i+1!=maximum:
                nums[i]+=nums[maximum]
                second=maximum
                maximum=i
            elif i+1==len(nums):
                maximum=i
            else:
                if i+2==len(nums):
                    if nums[i]>nums[maximum]:
                        second=maximum
                        maximum=i
                else:
                    nums[i]+=nums[second]
                    if nums[i]>nums[maximum]:
                        second=maximum
                        maximum=i
        return nums[maximum]
                