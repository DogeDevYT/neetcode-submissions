"""
ok wait I think the key distinction is that since we need to consider all the possible combiations of coins we need to take note of each coin choice we can make as well as the current target
ie.e.
dp(i, remaining) = number of distinct ways to make remaining using only coins[i:]
at each step we can either choose to take the current one and since coins are reusable we stay at the current index i
Raghav — 8:47 PM
or we could skip the current coin and advance to index i + 1
also the reason why I'm making it so that we can't come back once we leave a coin is to prevent duplciates like 2,1,2 and 2,2,1
so I think that would be
dp(i, r) = dp(i, r - coins[i]) + dp(i + 1, r)
"""
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = [[-1] * (amount + 1) for _ in range(len(coins))]

        def dp(i, remaining):
            # return we've found a valid way to split up coins
            if remaining == 0:
                return 1
            
            #return invalid case if we overshoot and go too fari n terms
            #of coins or remaining target so we need to return 0
            if remaining < 0 or i >= len(coins):
                return 0

            #remember to read from memoized table
            if memo[i][remaining] != -1:
                return memo[i][remaining]
            
            d_1 = dp(i, remaining - coins[i])
            d_2 = dp(i + 1, remaining) 
            
            memo[i][remaining] = d_1 + d_2
            return memo[i][remaining]
        
        return dp(0, amount)
            
            
