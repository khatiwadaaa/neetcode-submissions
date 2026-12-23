class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        lists=[]
        heapq.heapify(lists)
        res=[]
        for i in points:
            x=i[0]
            y=i[1]
            dist=((x**2)+(y**2))**(1/2)
            heapq.heappush(lists,[dist,i])
        
        for i in range(k):
            res.append(heapq.heappop(lists)[1])
        return res
            