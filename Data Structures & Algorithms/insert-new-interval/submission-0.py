class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.sort()
        latest=[]
        for i in range(0,len(intervals)):
            if intervals[i][0]>=newInterval[0]:
                if intervals[i][1]<=newInterval[1]:
                    continue
                if intervals[i][1]>=newInterval[1] and newInterval[1]>=intervals[i][0]:
                    newInterval=[newInterval[0],intervals[i][1]]
                else:
                    latest.append(newInterval)
                    for j in range(i,len(intervals)):
                        latest.append(intervals[j])
                    return latest
            elif intervals[i][0]<=newInterval[0]:
                if intervals[i][1]>=newInterval[0] and intervals[i][1]<=newInterval[1]:
                    newInterval=[intervals[i][0],newInterval[1]]
                elif intervals[i][1]>=newInterval[0] and intervals[i][1]>=newInterval[1]:
                    for j in range(i,len(intervals)):
                        latest.append(intervals[j])
                    return latest
                else:    
                    latest.append(intervals[i])
        latest.append(newInterval)
        return latest