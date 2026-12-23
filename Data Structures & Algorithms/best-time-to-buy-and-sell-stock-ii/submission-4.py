class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        l=0
        r=1
        total=prices[0]
        profit=0
        while r<len(prices):
            if prices[r]<prices[l]:
                
                profit+=prices[l]-total
                total=prices[r]
            r+=1
            l+=1
        if prices[len(prices)-1]>total:
            profit+=prices[len(prices)-1]-total
        
        
       
        return profit 
       


