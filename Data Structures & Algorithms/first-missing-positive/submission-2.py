class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:

        mydict={}
        maxi=0
        for i in nums:
            if i >0:
                mydict[i]=1
                if i>maxi:
                    maxi=i
        for i in range(1,maxi):
            if i not in mydict:
                return i
        
        return maxi+1
            