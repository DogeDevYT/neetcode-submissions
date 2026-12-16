"""
Wait we know that each subset has to have same sum becuase subsets need
to be split evenly which means both have to have same sum so we can check for opposite and if sum doesn't divide evenly we can return false early. 

In short: our target should be the sum of the numbers // 2
"""
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        
        target = sum(nums) // 2

        memo = [[None] * target for _ in range(len(nums))]

        """
        In short we can recursively find a target after taking/leaving induvidual elements like 0/1 knapsack
        """
        def dfs(i, curr_sum):
            if curr_sum == target:
                return True

            if i >= len(nums) or curr_sum > target:
                return False
            
            if memo[i][curr_sum] is not None:
                return memo[i][curr_sum]
            #take/leave
            memo[i][curr_sum] = dfs(i + 1, curr_sum + nums[i]) or dfs(i + 1, curr_sum)
            return memo[i][curr_sum]
        
        return dfs(0, 0)