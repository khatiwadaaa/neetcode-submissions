class StockSpanner:

    def __init__(self):
        self.arr=[]        

    def next(self, price: int) -> int:
        if len(self.arr)==0:
            self.arr.append([price,1])
            return 1
        else:
            if self.arr[-1][0]>price:
                self.arr.append([price,1])
                return 1
            else:
                count=1
                i=len(self.arr)-1
                while i>=0 and self.arr[i][0]<=price:
                    count+=self.arr[i][1]
                    i-=self.arr[i][1]
                self.arr.append([price,count])
                return count



# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)