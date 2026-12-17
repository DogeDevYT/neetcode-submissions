"""
yeah we can rewrite this as pow(x,n) = 1 iff n = 0, half*half iff n is even, and x*half*half iff n is odd
"""
class Solution:
    def myPow(self, x: float, n: int) -> float:
        def binary_multiply(n):
            #base case x^n == 0
            if n == 0:
                return 1
            
            #handle negative exponents with identity x^-n = 1 / x^n
            if n < 0:
                #make sure not to use floor division (whole number division)
                return 1 / binary_multiply(-n)
            
            half = binary_multiply(n//2)

            #handle even

            if n % 2 == 0:
                return half*half
            else:
                return x * half * half
        
        return binary_multiply(n)