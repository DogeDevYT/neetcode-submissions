"""
Wait I think I managed to get this off the jump the main idea is that we need to basically track weather we add/subtract at each index. But the key insight is that instead of tracking adding/subtracting each number, we track index and a running sum and use adding/subtracting as an index so that we get a recurrence relation like this:

dp(i, running_sum) = dp(i + 1, running_sum - nums[i]) + dp(i + 1, running_sum + nums[i])

we need to constantly keep taking both paths becuase we're trying to get the total number of different way to get to our target sum.
"""
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        #lets use a hashmap as a memoization tool here becuase we can memoize tuples like (index, target_sum) since we could also have a negative target sum and I dont want to normalize a double range to account for negatives
        memo = {}

        def dp(i, running_sum):
            #check our memo to see stored values
            if (i, running_sum) in memo:
                return memo[(i, running_sum)]
            
            #when we've reached the end of our array we need to chek weather or not our runnign sum is target and return accordingly
            if i == len(nums):
                return 1 if running_sum == target else 0

            #otherwise return normally
            memo[(i, running_sum)] = dp(i + 1, running_sum + nums[i]) + dp(i + 1, running_sum - nums[i])
            return memo[(i, running_sum)]

        return dp(0, 0) 