"""
Ok first solution I see, we can have a set for seen numbers and genuinely just calculate sum of squared digits and 
keep doing that over and over until we either hit 1 or see something in seen
"""
class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n != 1:
            if n in seen:
                return False
            
            seen.add(n)

            #compute sum of squared digits
            copy = n
            sum_of_squared = 0

            while copy > 0:
                curr_digit = copy % 10
                sum_of_squared += curr_digit ** 2
                copy //= 10
            
            n = sum_of_squared
        
        return True
        