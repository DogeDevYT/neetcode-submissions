"""
Wait I think I know how I can solve this with XOR: if we want a number to 
cancel itself out we need to XOR it with itself, but we can also use the complement of this property to prove that a duplicate doesn't exist. i.e.
we can take hte XOR of all eleemnts [0,n] and then take that XOR product and xor it with every element in nums becuase our missing number won't cancel out so we know thats our culprit
"""
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        xor_complement = 0
        for i in range(1, len(nums) + 1):
            xor_complement ^= i
        
        for num in nums:
            xor_complement ^= num
        
        return xor_complement