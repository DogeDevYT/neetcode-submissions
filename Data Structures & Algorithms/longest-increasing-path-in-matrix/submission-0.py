"""
Ok I think this a combination of number of islands in that we need to explore all possibilities and dp because we can use a dp memoization approach for indicies i,j and make a recurrence relation such that:

dp(i, j) = 1 + max out of 4 directions dp(r + dr, c + dc)
"""
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m, n = len(matrix), len(matrix[0])

        #initialize our list comprehension to generate a memoization for [m][n]
        memo = [[-1] * n for _ in range(m)]

        def dfs(i, j):
            if memo[i][j] != -1:
                return memo[i][j]
            
            #try our possible directions
            dir = [(-1, 0), (0, 1), (1, 0), (0, -1)]

            curr_max_path_len = 1

            for dr, dc in dir:
                r, c = i + dr, j + dc
                if r < 0 or r >= m:
                    continue
                if c < 0 or c >= n:
                    continue
                #make sure our path is actually INCREASING
                #skip anything that isn't
                if matrix[r][c] <= matrix[i][j]:
                    continue
                #make sure we dont add 1 extra every iteration
                curr_max_path_len = max(curr_max_path_len, 1 + dfs(r, c))
            
            memo[i][j] = curr_max_path_len
            return curr_max_path_len
        
        max_path_len = 1
        
        #now we need to make sure we run this on every cell, and utilize our dp to make sure we dont overprocess
        #becuase we could have an absolute minimum not hold the longest increasing path. also since max paths are 
        #guarenteed to be continually increasing, we dont have to worry about cycles therefore no visited
        #set is needed
        for r in range(m):
            for c in range(n):
                max_path_len = max(max_path_len, dfs(r, c))
        
        return max_path_len