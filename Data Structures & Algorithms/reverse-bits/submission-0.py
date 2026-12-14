"""
I can figure out how to do this in O(logN) becuase I can just convert to binary, reverse and convert back but I'm struggling to figure out how we can do this in O(1) time and space

Ok wait I think we figured this out, since we have a 32-bit number we can basically get the digit at the LSB with ((n >> i) & i) and if its 1 we set the correspodning bit in res (intiialized to 0) at position (31 - i) using res |= (1 << (31 - i))
"""
class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0

        for i in range(32):
            ith_bit = ((n >> i) & 1)

            if ith_bit == 1:
                res |= (1 << (31 - i))
        
        return res