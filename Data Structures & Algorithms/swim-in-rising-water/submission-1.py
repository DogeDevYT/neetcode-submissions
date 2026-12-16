"""
Wait I think the key insight to this problem is that the time to traverse a path is the highest elevation/water level during the path. Becuase swimming has zero cost we can use Dijkstras implementation with min heap such that each entry is

(max elevation so far, row, col) and at each step we just add whatever we need here. Dijkstra's works perfect here becuase we can use the min heap to quickly get the minimum max cost here the main bottleneck in my intuitition was thinking we needed to use Djikstra's as an additive cost exclusively but I realize it is far more versatile now. 
"""

import heapq

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        min_heap = [(grid[0][0], 0, 0)]
        n = len(grid)

        #bro I need to actually stop being ngmi I KEEP foretting the visited set
        #like we can't loop back over hte same path dummy
        visited = set()
        #also make sure to set starting location to be unique for each grid
        #dont assume its going to be 1
        visited.add((0, 0))

        while min_heap:
            curr_elevation, r, c = heapq.heappop(min_heap)

            #by the time we get here, our dijkstra's algorithm would've already been able to get the minimum time to get here by using t/minimum elevation
            if r == n - 1 and c == n - 1:
                return curr_elevation

            #we need to check all 4 direcitons becuase it doesn't necessarily
            #have to be in order
            dir = [(-1, 0), (0, 1), (1, 0), (0, -1)]

            for dr, dc in dir:
                nr, nc = r + dr, c + dc

                #skip adding invalid slots to min_heap for dijkstra's
                if nr < 0 or nr >= n or nc < 0 or nc >= n:
                    continue
                
                if (nr, nc) in visited:
                    continue
                
                heapq.heappush(min_heap, (max(curr_elevation, grid[nr][nc]), nr, nc))
                visited.add((nr, nc))
        
