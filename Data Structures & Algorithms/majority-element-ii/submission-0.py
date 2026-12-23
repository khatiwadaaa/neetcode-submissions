class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        mydict={}
        output=[]
        for i in nums:
            if i in mydict:
                mydict[i]+=1
            else:
                mydict[i]=1
        for j in mydict:
            if mydict[j]>(len(nums)//3):
                output.append(j)
        return output