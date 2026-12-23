"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals)==0 or len(intervals)==1:
            return True
        intervals.sort(key=lambda x: x.start)
        rr=[]
        rr.append([intervals[0].start,intervals[0].end])
        for i in range(1,len(intervals)):
            if intervals[i].start<rr[0][1]:
                return False
            rr[0][1]=intervals[i].end
        return True 
            