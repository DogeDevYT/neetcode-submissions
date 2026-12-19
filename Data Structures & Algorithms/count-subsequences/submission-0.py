"""
Ok so I think this problem is kinda like coin change 2 in that we are trying ot match some index i in s to a t index

such that:

dp(i, j) = 
{
    dp(i + 1, j + 1) + dp(i + 1, j) iff s[i] == t[j]
    dp(i + 1, j) otherwise
}

Basically we literally just calculate the number of subseuqences kinda like lcs
"""
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n, m = len(s), len(t)
        #list comprehension to easily create our memoization
        memo = [[-1] * m for _ in range(n)]

        def dp(i, j):
            #base case for solution/overshoot
            if j == m:
                return 1
            if i == n:
                return 0
            
            #check for instances of our dp before doing work again
            if memo[i][j] != -1:
                return memo[i][j]
            

            if s[i] == t[j]:
                memo[i][j] = dp(i + 1, j + 1) + dp(i + 1, j)
            else:
                memo[i][j] = dp(i + 1, j)
            
            return memo[i][j]
        
        return dp(0, 0)