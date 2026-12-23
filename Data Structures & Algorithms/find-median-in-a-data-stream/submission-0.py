class MedianFinder:

    def __init__(self):
        self.nums=[]
        heapq.heapify(self.nums)
    def addNum(self, num: int) -> None:
        heapq.heappush(self.nums,num)

    def findMedian(self) -> float:
        dummy=[]
        i=0
        if len(self.nums)==1:
            return float(self.nums[0])
        if len(self.nums)%2==1:
            n=len(self.nums)
            while i<(n/2):
                x=heapq.heappop(self.nums)
                dummy.append(x)
                i+=1
            for j in dummy:
                heapq.heappush(self.nums,j)
            return float(x)
        else:
            n=len(self.nums)
            while i<n/2-1 :
                dummy.append(heapq.heappop(self.nums))
                i+=1
            x=heapq.heappop(self.nums)
            y=heapq.heappop(self.nums)
            for j in dummy:
                heapq.heappush(self.nums,j)
            heapq.heappush(self.nums,x)
            heapq.heappush(self.nums,y)
            return float((x+y)/2)
            
        