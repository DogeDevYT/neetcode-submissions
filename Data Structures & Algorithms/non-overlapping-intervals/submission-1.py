"""
I think what we can do here is a meeting rooms I type apporach where we sort by start times and then go through start/end times and just "remove" items by skipping them if the new start time < current end time
"""
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], x[1]))

        prev = intervals[0]
        removals = 0

        for i in range(1, len(intervals)):
            prev_start, prev_end = prev[0], prev[1]
            curr_start, curr_end = intervals[i][0], intervals[i][1]

            #when 2 intervals conflict we need to make sure to choose the one
            #with earlier end time to maximize future interval selection
            if curr_start < prev_end:
                removals += 1

                if curr_end < prev_end:
                    prev = intervals[i]
                continue
            
            prev = intervals[i]
        
        return removals