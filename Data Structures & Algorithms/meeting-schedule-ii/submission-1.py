"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x:x.start)
        if len(intervals)==1 or len(intervals)==0:
            return len(intervals)
        maxi=float("-inf")
        mini=float("inf")
        for i in intervals:
            if i.start<mini:
                mini=i.start
            if i.end>maxi:
                maxi=i.end
        j=0
        rooms={}
        roomscount=0
        maximum=float("-inf")
        for i in range(mini,maxi):
            if i in rooms:
                roomscount-=rooms[i]
                del rooms[i]
            if intervals[j].start==i:
                while j<len(intervals) and  intervals[j].start==i:
                    if intervals[j].end in rooms:
                        rooms[intervals[j].end]+=1
                    else:
                        rooms[intervals[j].end]=1
                    roomscount+=1
                    if maximum<roomscount:
                        maximum=roomscount
                    j+=1
                if j==len(intervals):
                    return maximum
        return maximum
                
                