class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 0
        mydict=[[False,float("inf")]]*(len(nums)+1)
        mydict[len(nums)-1]=[True,0]
        for i in range(len(nums)-2,-1,-1):
            if i+nums[i]>=len(nums)-1:
                mydict[i]=[True,1]
            else:
                j=i
                mini=float("inf")
                found=False
                while j<=i+nums[i]:
                    if j <len(nums):
                        if mydict[j][0]==True and mydict[j][1]<mini:
                            found=True
                            mini=mydict[j][1]
                    j+=1
                        
                if found==True:
                    mydict[i]=[True,1+mini]
        if mydict[0][1]!=float("inf"):
            return mydict[0][1]
        