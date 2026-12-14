"""
Ok for this one I think all we need to do is store a 2-d DP array and just
add one for every possible unique move we make to that specific array node, becuase we want unique paths INTO that array node

oh also I am assuming no ciruclar loops because that basically means we have infinite paths now i.e. every move we make brings us closer to our goal

ok so treating this like BFS was the fundementally wrong approach, what we should've done was add the paths from the left and the top together I was REALLY overcomplciating it
"""

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        #initialize our dp grid
        dp = [[0] * n for _ in range(m)]

        #remember to initialize our base case of the origin at (0,0)
        dp[0][0] = 1
        #(we only have 1 way to get to the origin)

        for r in range(m):
            for c in range(n):
                if r > 0:
                    dp[r][c] += dp[r-1][c]
                if c > 0:
                    dp[r][c] += dp[r][c-1]
            
        #now that we're done looking through all possibilities, return our solution at m-1, n-1
        return dp[m-1][n-1]