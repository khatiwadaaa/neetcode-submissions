class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        import math
        found=False
        piles=sorted(piles)
        
        top=1
        bottom=piles[len(piles)-1]
        ans = bottom
        
        while top<=bottom:
            sum=0
            mid=(top+bottom)//2
            if mid == 0: break
            num=mid
            for i in piles:
                val=i/num
                sum+=math.ceil(val)
        
            if sum<=h:
                ans = num
                bottom=mid-1
            else:
                top=mid+1
        return ans