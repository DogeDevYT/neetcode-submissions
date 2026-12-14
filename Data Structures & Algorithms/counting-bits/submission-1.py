"""
Ok after getting the pattern down I think our recurrnce relation is as follows:

num_ones[i] = num_ones[i - i // 2] + 1

let's see if we can use bottom up memoized DP to solve this
"""
class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n + 1)
        
        for i in range(1, n + 1):
            dp[i] = dp[i // 2] + i % 2

        return dp