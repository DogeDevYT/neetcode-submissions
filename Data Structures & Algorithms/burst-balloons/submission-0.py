class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]
        n = len(nums)

        memo = [[-1] * n for _ in range(n)]

        def dp(l, r):
            if r - l <= 1:
                return 0
            
            if memo[l][r] != -1:
                return memo [l][r]
            
            res = 0

            for k in range(l + 1, r):
                coins = nums[l] * nums[k] * nums[r]

                coins += dp(l, k) + dp(k, r)

                res = max(res, coins)

            memo[l][r] = res
            return res
        return dp(0, n -1)