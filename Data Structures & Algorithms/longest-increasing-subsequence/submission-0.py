"""
Ok this problem might lowkey be simple, all we need to do is store a memoizaiton of the longest increasing subsequence at some index i, which means we can either choose hte current index or the index at some j such that

dp[i] = max(dp[i], dp[j] + 1)
"""
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)
        n = len(nums)

        # Iterate through every possible ending index i

        for i in range(n):
            # Examine every previous index j
            for j in range(i):
                # Extend compatible subsequences
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        # return the longest Subsequence found
        return max(dp)