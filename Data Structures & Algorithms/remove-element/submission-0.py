class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        output=[]
        for i in nums:
            if i!=val:
                output.append(i)
        k=len(output)
        for j in range(k, len(nums)):
            output.append("_")
        nums[:]=output
        return k