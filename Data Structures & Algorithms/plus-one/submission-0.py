"""
I think we can simulate this as we move right to left deadass
"""
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = False

        digits[len(digits) - 1] += 1

        if digits[len(digits) - 1] >= 10:
            carry = True
            digits[len(digits) -1] -= 10

        for i in range(len(digits) - 2, -1, -1):
            if carry:
                digits[i] += 1
            
            if digits[i] >= 10:
                carry = True
                digits[i] = digits[i] - 10
            else:
                carry = False
        
        if carry:
            digits.insert(0, 1)
        
        return digits