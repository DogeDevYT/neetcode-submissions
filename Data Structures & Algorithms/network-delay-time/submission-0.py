"""
Dijkstra's implementation
here we go

Apparently dijkstras uses a min-heap of (total_time, node) and each signal entry would be a possible signal arrival and we should process earliest arrival first

1. start with (0, k) in the heap. The signal should start at node k at time 0.
2. Pop the node with the smallest total time. If you've already visited it, skip it. Otherwise this is its EARLIEST ARRIVAL TIME, so mark it as visited.
3. For each outgoing edge node -> neighbor with weight w. push (total_time + w, neighbor) if neighbor is unvisited
4. Repeat until you've visited all n nodes or the heap runs out. The time when you visit the last node is the network delay. If you run out first, return -1
"""
from collections import defaultdict
import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #convert our list of connections into weighted adjacency lists
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))
        
        #keep track of nodes we already visited using our min heap so we don't bother wasting computation time on nodes we've already optimzied with our min heap
        visited = set()
        #initialize our min_heap with our node with our signal is starting from
        min_heap = [(0, k)]
        heapq.heapify(min_heap)

        #store our network delay that we update whenever we find a new max total time to visit a certain node
        network_delay = 0

        while min_heap:
            #remember to use heapq.heappop() not list.pop()!
            #if I do list.pop() it just returns the last element in the list
            #in the way python stores it! not the top of our min_heap
            total_time, curr_node = heapq.heappop(min_heap)

            #skip node if we've already visited it
            if curr_node in visited:
                continue

            #mark node as visited now
            visited.add(curr_node)

            #update our network delay
            network_delay = max(network_delay, total_time)

            #push every node in our adjaceny list to our min heap to process
            for v, w in graph[curr_node]:
                heapq.heappush(min_heap, (total_time + w, v))
        
        #only return our maximum network delay if we were able to visit
        #otherwise return -1
        return network_delay if len(visited) == n else -1


