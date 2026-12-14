"""
Yea I'm ngl my initial instict of having a simulation to see if we can actually do a full circle is right but I'm just not sure how we're supposed to apply greedy to this i could only come up with brute force

ok so the hint says we start with a variable total to track gas balance and initialize the result index to 0, as we iterate through the array with index i, we accumulate the difference (gas[i] - cost[i]) and if total becomes negative at any index we basically incremnet our result index and simulate again
"""
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        #if the sum(gas) < sum(cost) we can automatically return false
        #and not bother to run anything because we know theres not
        #enough gas to make a full loop
        #another reaason we check this now is to make sure we don't get an infinite loop later
        if sum(gas) < sum(cost):
            return -1

        total, res = 0, 0

        for i in range(len(gas)):
            total += (gas[i] - cost[i])

            if total < 0:
                total = 0
                res = i + 1
        return res
        
