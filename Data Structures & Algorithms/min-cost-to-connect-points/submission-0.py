"""
We can use either Prim's/Kruskal's for this problem but for this I think I will use 

ok I think I figured it out, instead of just going in range, all we need to do is only iterate once from i to len(points) - 1 becuase we dont want to check nodes we haven't processed yet
"""
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        #use this as a helper method to calculate manhattan distance for
        #2 points
        def manhattan(p1: List[int], p2: List[int]):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
        
        #initialize a best array to store minimum edge weights
        best = [float('inf')] * len(points)
        #make sure to start at (0,0) for freeskies
        best[0] = 0
        #make sure we dont visit nodes we've already established as optimal cost
        visited = [False] * len(points)
        #use this to track total cost using Prim's
        total = 0
        

        for _ in range(len(points)):
            #pick the index of the unvisited point with lowest connection cost
            unvisited = [j for j in range(len(points)) if not visited[j]]
            i = min(unvisited, key=lambda j: best[j])

            visited[i] = True
            total += best[i]

            for j in range(len(points)):
                if not visited[j]:
                    best[j] = min(best[j], manhattan(points[i], points[j]))
        
        return total