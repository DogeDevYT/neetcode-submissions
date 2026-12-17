"""
Ok this is a classic dijkstra's problem here imo we can just index our min heap by (cost, stops, node) and basically just prioritize cost and then minimum stops to our heap so that we dont hit our min stops.

Lets also add a calm visited set in there so that we can prune out the nodes with minimum cost from our search window that we're already established
"""

from collections import defaultdict

import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        visited = set()

        min_heap = []

        #build our adjacency list for dijkstra's

        adj_list = defaultdict(list)

        for u, v, price in flights:
            adj_list[u].append((v, price))
        
        heapq.heappush(min_heap, (0, 0, src))

        while min_heap:
            curr_cost, curr_stops, curr_node = heapq.heappop(min_heap)

            #skip nodes we already have processed to be minium
            if (curr_node, curr_stops) in visited:
                continue

            #check if we reached our destination
            #since we're using a min heap we could guarentee our first 
            #instanc of destination was minimum cost
            if curr_node == dst:
                return curr_cost
            
            #remember to skip if we already reached max stops for furtehr additions
            if curr_stops == k + 1:
                continue

            for v, price in adj_list[curr_node]:

                heapq.heappush(min_heap, (curr_cost + price, curr_stops + 1, v))
            visited.add((curr_node, curr_stops))
        return -1


