"""
Wait I think we can pattern match this to course schedule 2 becuase we basically want a topological ordering of the words here, given that the embedded orderings are postulated to be in order. 

algorithm:

1. Construct an adjacency map and indegree map of characters
2. initialize a queue with every character whose indegree is zero
3. pop characters, append them to the result, and decrement their neighbors' indegrees
4. enqueue neighbors whose indegrees reach zero
5. if we haven't processed every unique character, theres a cycle so return "" meaning we have an invalid claim
"""

from collections import deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        indegree = {c: 0 for word in words for c in word}
        # for this example, we need to initlize adjacency map AFTER our indegree becuase we might get something like ["za", "zb"] which would cause issues since z doesn't have any prior nodes but its mentione din both
        adj = {c: set() for c in indegree}

        #use this to store our lexogrphaically increasing order by the new lagnauge rules
        result = []

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]

            #check to make sure we dont hit the edge case where a prefix appears after the word that uses it i.e. ["abc", "ab"]
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            
            #remember we need to populate indegree and adjacency maps by comparing differences between TWO WORDS
            for u, v in zip(w1, w2):
                if u != v:

                    #add to our outbound adj map if necessary
                    if v not in adj[u]:
                        adj[u].add(v)
                        #update indegree only when adding a new edge becuase it represents the number of DISTINCT incoming edges
                        indegree[v] += 1
                    #need to add this here so we dont repeatedly find constraints from word to word
                    break
        
        #run kahns fr
        q = deque([key for key, value in indegree.items() if value == 0])
        #update result with our start nodes
        for key, value in indegree.items():
            if indegree[key] == 0:
                result.append(key)

        while q:
            curr = q.popleft()

            for v in adj[curr]:
                indegree[v] -= 1

                if indegree[v] == 0:
                    result.append(v)
                    q.append(v)
        
        return "".join(result) if len(result) == len(indegree) else ""