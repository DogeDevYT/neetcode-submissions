"""
I know this isn't technically DP but I see a solution where we can just use a sliding window and repeatedly
calculate the product of the subarray in our window since subarrays can't have "gaps" of elements in them

Ok update that approach is actually brute force what we need is kadane's algorithm:

In the classic maximum-sum subarray, we only track one value (current maximum sum). Thats not enough for products because a negative * negative = positive and a very small negative product can suddenly become the maximum after multiplying by another negative

becuase of this, we must track 2 values:
curMax, which is hte maximum product ending at this index
curMin: minimum product ending at this index

curMin matters becuase if the current number is negative, multipying it with curMin might product a new maximum, zeros are naturally handled because choosing num alone can reset the product.

The algorithm runs as follows:

1. intiailize res = first element (answer so far)
curMax = 1, curMin = 1

2. for each number num in the array:
- Temporarily store curMax * num (becuase curMax will be updated)
- Update curMax as the maximum of:
    - num (start new subarray)
    - num * curMax (extend previous max)
    - num * curMin (negative flip case)
- Update curMin as the minimum of:
    - num
    - previous curMax * num
    - num * curMin
- Update res = max(res, curMax)
3. return res
"""

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        curMax, curMin = 1, 1

        for num in nums:
            #remember to store the current curMax * num becuase
            #curMax will be updated later
            temp = curMax * num

            curMax = max(num, temp, curMin * num)
            curMin = min(num, temp, curMin * num)

            res = max(res, curMax)
        return res

