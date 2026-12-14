"""
ok I think for this solution all we need to do is keep goal fixed, but now we we should move goal wheenver we find the first jump that can get there as we iterate through the left

ok wait just looked at solution and I realized that we can just treat this like a BFS problem where we want to minimize "levels" each jump can take us down a level to a jump node from [1, max(jump)] so we want to use this metric to minimize our jumps

1. initialize res = 0 to count number of jumps,
l = 0, r = 0 to represent current reachable range

2. while the right boundary r has not reached the last index
3. for all indicies i in the current range [l, r]
- compute the farthest index reachable using one more jump: farthest = max(i + nums[i])
4. After scanning the range:
- update the  next range l = r + 1, r = farthest
- increment the jump count res
5. reapet until the last index is included in the range
6. return res
"""
class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        l, r = 0, 0

        while r < len(nums) - 1:
            farthest = 0
            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])
            l, r = r + 1, farthest
            res += 1
        return res