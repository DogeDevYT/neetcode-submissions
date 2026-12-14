"""
Ok after some prompting for hints from AI I think I built intuition for this problem. I think the whole idea is to complete the Eulerian circuit using Hierholzer's algorithm. I dont know what the algortihm is but the method looks to be:

dfs on every node:
    - take lexographicaly least element from connecting each airport
    - append this lexographically least element to our result
    - dfs on other elements
    - reverse at the very end to guarentee lexograhpically least ordering on all of them
"""
from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        #I think to start off we should built a lexographically decreasing ordering adjacency list
        adj_list = defaultdict(list)

        for u, v in tickets:
            adj_list[u].append(v)
        
        #now sort in lexographically decreasing order
        for key in adj_list.keys():
            adj_list[key].sort(reverse=True, key=lambda x: x)

        #final itinerrary to return
        itinerary = []
        
        """
        I want to build this eulerian circuit using dfs as a method to topologically sort I think, but we're sorting in reverse becuase we want to reverse this at the end 
        """
        def dfs(airport: str):
            #pop destination before recursing and then append to current airport after while loop finishes
            while adj_list[airport]:
                destination = adj_list[airport].pop()
                dfs(destination)
            itinerary.append(airport)
        
        #we can use JFK as our starting location!
        dfs("JFK")
        return itinerary[::-1]