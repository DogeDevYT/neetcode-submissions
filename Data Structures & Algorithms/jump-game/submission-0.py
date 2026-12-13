"""
Ok I think the best way to work on this
is to work out way backwards in that we start at hte end as our goal index
and then repeatedly see if theres a way we can get here
from our previous indicies and store the minimum
goal index we can get to if its 0 (start of array), we know we can get there

1. initialize goal as the last index of our array
2. iterate from the second last index down to index 0
3. for each index i:
    - check if i + nums[i] >= goal
    - if yes, update goal = i becuase i can reach previous goal
4. After the loop finishes:
    - if goal == 0 return true
    - otherwise return false
"""
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1

        for i in range(goal - 1, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        
        return goal == 0