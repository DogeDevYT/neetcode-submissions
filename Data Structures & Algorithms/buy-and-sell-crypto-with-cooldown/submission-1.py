"""
the real 2-d element here comes from the fact that we have different choices to make depending on weather we're buying/selling our neetcoin
i.e. our recurrence relations for our dp(time, holding?) is
dp(i, False) = max(-prices[i] + dp(i + 1, True), dp(i + 1, False))

and 

dp(i, True) = max(+prices[i] + dp(i + 2, False), dp(i + 1, True))

our base case should be when we return 0 at the end of our trading days. Since Python evaluates 0/1 as Falsy/Truthy we can use False/True as indicies.
"""
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[None] * 2 for _ in range(len(prices))]

        def dfs(i, selling):
            if i >= len(prices):
                return 0
            
            #remember to add base case check to make sure we have something
            if dp[i][selling] is not None:
                return dp[i][selling]
            
            if not selling:
                dp[i][False] = max(-prices[i] + dfs(i + 1, True), dfs(i + 1, False))
                return dp[i][False]
            else:
                dp[i][True] = max(+prices[i] + dfs(i + 2, False), dfs(i + 1, True))
                return dp[i][True]
        
        return dfs(0, False)