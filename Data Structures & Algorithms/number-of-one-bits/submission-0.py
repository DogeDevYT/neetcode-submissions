"""
Ok this problem should be really easy because I can just convert this number
to a binary number like normal except this time everytime we find a remainder of one after mod 2 we can just increment our number count
"""
class Solution:
    def hammingWeight(self, n: int) -> int:
        number = 0

        while n > 0:
            number += n % 2
            n //= 2
        
        return number