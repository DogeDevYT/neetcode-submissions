"""
I know a DP/greedy solution to this already called Kadane's algoirhtm


basically we keep track of our running total and then choose weather 
to extend our running total or choose to start a new running total w no history
"""
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        running_total = best = nums[0]

        for num in nums[1:]:
            running_total = max(running_total + num, num)
            best = max(running_total, best)
        
        return best