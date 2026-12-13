"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

"""
Yea honestly I think this should be really shrimple where we just sort our intervals by start time and then keep a record of previous interval and then just keep a prev entry and use that
"""
class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: (x.start, x.end))
        
        #we know we can fit everything if we have <= 1 meeting
        if len(intervals) <= 1:
            return True

        prev = intervals[0]

        for i in range(1, len(intervals)):
            prev_start, prev_end = prev.start, prev.end
            curr_start, curr_end = intervals[i].start, intervals[i].end

            if curr_start < prev_end:
                return False
            
            #"increment" prev
            prev = intervals[i]

        return True