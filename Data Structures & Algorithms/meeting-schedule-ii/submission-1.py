"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

"""
I think one thing we can so is store a min heap of start/end times and repeatedly keep checking heap length on every add.

But first I think we need to sort by start time in ascending order so lets do that.

actually wait we only need an end time heap becuase thats whats going to tell us when our meetings end
and denotes the number of currently active meetings

wait actually we might only need to iterate through the interval items here
"""

import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        #base case when we only need one/zero meeting rooms
        if len(intervals) == 0:
            return 0
        elif len(intervals) == 1:
            return 1

        #sort with custom key where we prioritize start time
        intervals.sort(key=lambda x: (x.start, x.end))

        max_meeting_rooms = 0

        #create our min heap of end times
        end_heap = []
        heapq.heapify(end_heap)

        for interval in intervals:
            start, end = interval.start, interval.end

            #flush our heap to current start time
            #update, remember to flush times when the start time is exaclty equal to end time
            while end_heap and end_heap[0] <= start:
                heapq.heappop(end_heap)
            
            #add to our end heap times if we end up with a conflicting time, meaning another meeting
            #room is required
            if not end_heap or start < end_heap[0]:
                heapq.heappush(end_heap, end)
                #update our maximum meeting rooms needed
                max_meeting_rooms = max(len(end_heap), max_meeting_rooms)
        
        return max_meeting_rooms


