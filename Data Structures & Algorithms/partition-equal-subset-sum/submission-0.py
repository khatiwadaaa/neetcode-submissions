class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        ll=set()
        total=0
        ll.add(0) 
        for i in nums:
            total+=i
        if total%2==1:
            return False
        for i in range(len(nums)-1,-1,-1):
            ll=list(ll)
            leng=len(ll)
            for j in range(len(ll)):
                if ll[j]+nums[i] not in ll:    
                    ll.append(ll[j]+nums[i])
            ll=set(ll)
            if int(total/2) in ll:
                return True  
                
        return False           