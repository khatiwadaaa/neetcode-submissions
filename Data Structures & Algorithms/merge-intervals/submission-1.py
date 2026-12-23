class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        prev=intervals[0]
        output=[]
        for i in range(1,len(intervals)):
            if intervals[i][0]==prev[0]:
                prev=[intervals[i][0],max(intervals[i][1],prev[1])]
            else:
                if intervals[i][0]<=prev[1]:
                    prev=[prev[0],max(prev[1],intervals[i][1])]
                elif intervals[i][0]>prev[1]:
                    output.append(prev)
                    prev=intervals[i]
        output.append(prev)
        return output