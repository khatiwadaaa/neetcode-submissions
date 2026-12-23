class MedianFinder:

    def __init__(self):
        self.minheap=[]
        self.maxheap=[]
        heapq.heapify(self.minheap)
        heapq.heapify(self.maxheap)
    def addNum(self, num: int) -> None:
        x=0
        y=0
        if len(self.minheap)==len(self.maxheap):
            if len(self.minheap)!=0:
                x=heapq.heappop(self.minheap)
                if num>x:
                    heapq.heappush(self.maxheap,-x)
                    heapq.heappush(self.minheap,num)
                else:
                    heapq.heappush(self.minheap,x)
                    heapq.heappush(self.maxheap,-num)
            else:
                heapq.heappush(self.maxheap,-num)
        else:
            
            x=heapq.heappop(self.maxheap)
            x=-x
            if x>num:
                heapq.heappush(self.minheap,x)
                heapq.heappush(self.maxheap,-num)
            else:
                heapq.heappush(self.maxheap,-x)
                heapq.heappush(self.minheap,num)
                

    def findMedian(self) -> float:
        x=0
        y=0
        if (len(self.maxheap)+len(self.minheap))%2==1:
            return float(-self.maxheap[0])
        else:
            return float((-self.maxheap[0]+self.minheap[0])/2)
            
        