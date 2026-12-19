"""
Ok I aftter reading the hints I think I get the general idea here:

we can initially declare res as an integer with a value of 0 and keep whole number dividing the integer by 10, like binary
conversion but before appending we have a MAX/MIN variable and check for overflow before updating res namely
if res > MAX / 10 or res < MIN / 10 return zero, if res = MAX / 10 and current digit > MAX % 10 return 0, and vice versa for min, otherwsie append digit to res and continue
"""
class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        sign = -1 if x < 0 else 1
        x = abs(x)

        limit = 2**31 if sign == -1 else 2**31 - 1

        while x > 0:
            curr_digit = x % 10

            if res > limit // 10:
                return 0

            if res == limit // 10 and curr_digit > limit % 10:
                return 0

            res = res * 10 + curr_digit
            x //= 10

        return sign * res