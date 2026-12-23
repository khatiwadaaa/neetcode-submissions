class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l,r=max(weights),sum(weights)
        res=r
        def shipsize(cap):
            total=0
            ship=1
            for i in weights:
                if total+i>cap:
                    total=0
                    ship+=1
                
                total+=i
            return ship<=days
        while l<=r:
            mid=(l+r)//2
            if shipsize(mid):
                res=mid
                r=mid-1
            else:
                l=mid+1
        return res