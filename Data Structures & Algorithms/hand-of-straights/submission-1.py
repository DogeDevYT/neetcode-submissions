"""
I think we can do this problem efficiently with a Counter class, basically it works by counting frequency and then using that to basically check for x - 1 elements
"""

from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        """whenever we have a hand that isn't divisible by length of group size we can automatically return false becuase if len(hand) = 10 and group size = 3, we will always have 1 card left over even if we make 3 perfect straights"""
        if len(hand) % groupSize != 0:
            return False


        #use this to keep track of card counts of a certain type
        counts = Counter(hand)

        """
        we can actually get away with having 2 nested loops here:

        outer loop: stores the largest element to start our streak

        inner loop: iterates group size smaller so that we can check to make sure we have enough cards for our group size
        """
        for largest in sorted(hand, reverse=True):
            if counts[largest] == 0:
                continue
            
            for curr in range(largest, largest - groupSize, -1):
                if counts[curr] == 0:
                    return False
                counts[curr] -= 1
        
        return True

