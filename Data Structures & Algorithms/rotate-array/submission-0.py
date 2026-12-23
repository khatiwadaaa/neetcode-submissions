class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        rotation=k%len(nums)
        new=[0]*len(nums)
        for i in range(len(nums)):
            new[(i+rotation)%len(nums)]=nums[i]
        nums[::]=new



        