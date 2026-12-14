"""
I think the idea with this problem is that we're checking to see if some dfs(i) can split s[i:] into dictionary words

i.e. dfs(i) = True iff s[i:] can be split into dictionary words

sucess = i == len(s), we used up the whole string, return true
failure: every matching word leads to a dead end, or no word matches at i
memoization: if we've already solved dfs(i), reuse its cached True or False we're trying to cache weather or not the remaining suffix can be split
"""
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        #convert out wordDict into a set for faster lookups
        wordDict = set(wordDict)

        #memoize weather a cached dfs(i) can be solved so we can cache True/False
        #update: we need to have 3 states, unvisited, true, and False
        # 0 = unvisited, 1 = true, -1 = false
        memo = [0] * (len(s) + 1)

        #set our final chracter to true
        memo[len(s)] = 1

        def dfs(i: int):
            #exit early if we've going down a path that already works/doesn't work
            if memo[i] == 1:
                return True
            elif memo[i] == -1:
                return False
            
            #run through all possibilites we have left in our word dict
            for word in wordDict:
                l = len(word)
                if s[i:i + l] == word and dfs(i + l):
                    memo[i] = 1
                    return True

            memo[i] = -1
            #return our original status when we evaluating all possibilites
            return False
        
        return dfs(0)
        

            