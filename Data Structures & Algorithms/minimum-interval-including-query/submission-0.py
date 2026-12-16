"""
Ok, I solved this problem at work today and I think the keyinsight is that we process queries in ascending order, which means we don't have to reconisider every interval for every query

Algorithm:
1. sort intervals by their left endpoints
2. process queries in sorted order
3. for each query q:
    - Push every uncompressed interval whose left <= q into our min heap
    - Pop intervals from the heap while the top intervals right < q
    - the top of our heap now represents the smallest valid interval containing q
"""

import heapq

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda x: (x[0]))

        min_heap = []

        solution = {}

        j = 0

        for q in sorted(queries, key=lambda s: s):
            while j < len(intervals) and intervals[j][0] <= q:
                size = intervals[j][1] - intervals[j][0] + 1
                heapq.heappush(min_heap, (size, intervals[j][1]))
                j += 1
            
            while min_heap and min_heap[0][1] < q:
                heapq.heappop(min_heap)
            
            solution[q] = min_heap[0][0] if min_heap else -1
        
        return [solution[q] for q in queries]
            
        