"""
the key insight is that we can add our i index from string 1 and j index from string 2 to reach out k index in string 3
if s1[i] == s3[i + j], then we need to indcrease i + 1 and continue

if s2[j] == s3[i + j], then we need to increase j + 1 and continue

however we also need to check both branches in case both of them hit since theres only one outcome where the string is interwoven correctly
"""

from functools import cache

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        #a quick sanity check we can do is checking to see if the string lengthes add up to s3 length properly becuase we are interweaving
        if m + n != len(s3):
            return False
        
        #use pythons @cache decorator to memoize function calls so we won't have to use an acutal memo for this
        @cache
        def dp(i, j):
            k = i + j

            #sucess base case
            if i == m and j == n:
                return True

            take_s1 = i < m and s1[i] == s3[k] and dp(i + 1, j)
            take_s2 = j < n and s2[j] == s3[k] and dp(i, j + 1)

            return take_s1 or take_s2
        
        return dp(0, 0)