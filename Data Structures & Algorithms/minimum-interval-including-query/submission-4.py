class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        mydict={}
        copy=sorted(queries)
        output=[]
        intervals.sort(key=lambda x:x[0])
        for i in copy:
            j=0
            while j<len(intervals) and intervals[j][0]<=i:
                if intervals[j][0]<=i and intervals[j][1]>=i:
                    if i in mydict:
                        mydict[i]=min(mydict[i],intervals[j][1]-intervals[j][0]+1)
                    else:
                        mydict[i]=intervals[j][1]-intervals[j][0]+1
                j+=1
        for j in queries:
            if j not in mydict:
                output.append(-1)
            else:
                output.append(mydict[j])
        return output