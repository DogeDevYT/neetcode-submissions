"""
I think we can solve this by asking can the substring s[i:] match the pattern p[j:] but we do need to pay special attention to the * character if it has a . before it
"""
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        
        cache = {}
        def dfs(i, j):
            #if our pattern runs out return true iff our string is finished
            if j == n:
                return i == m
            
            if (i, j) in cache:
                return cache[(i, j)]

            #we have a matching character iff our characters match or we have a wildcard character
            match = i < m and (s[i] == p[j] or p[j] == ".")

            if (j + 1) < n and p[j + 1] == "*":
                #choose to skip our any number wildcard or have a matching current character and progress
                cache[(i, j)] = dfs(i, j + 2) or (match and dfs(i + 1, j))
                return cache[(i, j)]
            
            if match:
                cache[(i, j)] = dfs(i + 1, j + 1)
                return cache[(i, j)]
            
            #default case is no match
            cache[(i, j)] = False
            return False
        return dfs(0,0)
