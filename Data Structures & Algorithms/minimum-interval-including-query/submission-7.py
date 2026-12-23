import heapq
class Solution:
    def minInterval(self, intervals: List[List[int]], queries:
        List[int]) -> List[int]:
        
        mydict={}
        copy=sorted(queries)
        intervals.sort()
        h=[]
        output=[]
        j=0
        
        for i in copy:
            br=False
            while j<len(intervals) and i>=intervals[j][0]:
                heapq.heappush(h,(intervals[j][1]-intervals[j][0]+1,intervals[j][1]))
                j+=1
            if h:
                seek=heapq.heappop(h)
                while seek[1]<i:
                    if h:
                        seek=heapq.heappop(h)
                    else:
                        mydict[i]=-1
                        br=True
                        break
                if br==True:
                    continue
                else:
                    heapq.heappush(h,seek)
                    mydict[i]=seek[0]
            else:
                mydict[i]=-1
            
        for j in queries:
            output.append(mydict[j])
        return output