class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        mydict={}
        for i in nums:
            if i in mydict:
                return i
            else:
                mydict[i]=1