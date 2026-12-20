"""
Wait I think I got it. The whole idea of 2-D DP here is to denote the RANGES not a singular current optimization

We select the maximum from a range of elements such that we optomize the LAST operation, not our FIRST one

i.e which balloon should I pop last to maximize the combined reward from optimally popping both sides and then popping k itself. 

dp(l, r) = max(l < k < r) 
{
dp(l, k) + dp(k, r) + nums[l]*nums[k]*nums[r]
}

I think our base case (left pointer >= right pointer) is also equal to zero becuase this means we have no more balloons
left in our range to pop/test
"""
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        #pad nums with 1s on both sides for our comparisons
        nums = [1] + nums + [1]

        n = len(nums)

        #create our memoization for our entire range here
        memo = [[-1] * n for _ in range(n)]

        def dp(l, r):
            #check for base case of crossed range
            if l >= r:
                return 0
            
            #check for memoization entry
            if memo[l][r] != -1:
                return memo[l][r]
            
            #check for all k split points from l + 1 to r - 1
            #we need to check from l + 1 to r - 1 becuase we need to accoutn for the edges being products as well
            #and we know no edges will have maximums becuase it will be just one as opposed to a potentialy larger
            #number
            res = 0

            for k in range(l + 1, r):
                coins = 0
                coins += dp(l, k)
                coins += dp(k, r)
                #we are asking what is the coins amoutn if we leave k to the LAST balloon
                coins += nums[l] * nums[k] * nums[r]

                res = max(res, coins)
            
            memo[l][r] = res
            return memo[l][r]
        
        return dp(0, n-1)

        