"""
ok I think for this solution all we need to do is keep goal fixed, but now we we should move goal wheenver we find the first jump that can get there as we iterate through the left
"""
class Solution:
    def jump(self, nums: List[int]) -> int:
        goal = len(nums) - 1
        jumps = 0

        while goal > 0:
            for i in range(goal):
                if i + nums[i] >= goal:
                    goal = i
                    jumps += 1
                    break
        
        return jumps