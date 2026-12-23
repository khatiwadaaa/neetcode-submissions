class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        mydict={}
        mydict[0]=1
        total=0
        prefixsum=0
        for i in nums:
            prefixsum+=i
            if prefixsum-k in mydict:
                total+=mydict[prefixsum-k]
                if prefixsum in mydict:
                    mydict[prefixsum]+=1
                else:
                    mydict[prefixsum]=1
            else:
                if prefixsum in mydict:
                    mydict[prefixsum]+=1
                else:
                    mydict[prefixsum]=1
        return total