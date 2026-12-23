class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        mydict={}
        for i in nums:
            if i in mydict:
                mydict[i]+=1
            else:
                mydict[i]=1
        maxi=0
        num=float("-inf")
        for i in mydict:
            if mydict[i]>maxi:
                maxi=mydict[i]
                num=i
        return num
            