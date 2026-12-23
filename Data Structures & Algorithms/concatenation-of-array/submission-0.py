class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        j=len(nums)
        for i in range(0,j):
            nums.append(nums[i])
        return nums