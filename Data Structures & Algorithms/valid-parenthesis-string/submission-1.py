"""
Wait I might have it here, instead of using a stack and simulating, we could try counting the number of unmatched opening parenthesis as a range i.e.

low: minimum possible number of unmatched opening parenthesis
high: maximum possible number of unmatched opening parenthesis

a "(" low +1, high +1 becuase we now have one more possible opening parentheiss hands down
a ")" low -1, high -1 becuase we now have one less possible opening parentheiss hands down
a "*" low -1, high +1 because we can widen our spread of parenthesis

However the main crux of this method has 3 important points:
1) high >= 0, otherwise we will have too many closed parenthesis
2) low should be clamped to 0 becuase we can't have a negative number of unmatched opening parenthesis
3) low == 0 by the end so we know we've closed all parenthesis
"""
class Solution:
    def checkValidString(self, s: str) -> bool:
        low, high = 0, 0

        for char_s in s:
            if char_s == "(":
                low += 1
                high += 1
            elif char_s == ")":
                low -= 1
                high -= 1
            else:
                low -= 1
                high += 1
            
            #check to make sure we dont have too many closing
            if high < 0:
                return False
            
            #clamp to zero
            low = max(0, low)

        return low == 0