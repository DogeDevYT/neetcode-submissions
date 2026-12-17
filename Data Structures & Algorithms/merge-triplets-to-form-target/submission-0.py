"""
Wait it just clicked for me. Because we're always taking the max for each parameter, we can iterate through at hte start and throw out any parameters that are greater than our target paremters, after we do this we can literally just simulate our max parameter until we either hit our target or run out of stuff to merge to increase.

Actually we dont even have to SIMULATE, we can literally just check if any paramter in our triplet matches our target index bruh i was so ngmi for that
"""
class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        found = [False, False, False]

        for triplet in triplets:
            first, second, third = triplet[0], triplet[1], triplet[2]

            #skip overshoots
            if first > target[0] or second > target[1] or third > target[2]:
                continue
            
            if first == target[0]:
                found[0] = True
            if second == target[1]:
                found[1] = True
            if third == target[2]:
                found[2] = True
        
        #this function just returns weather all values in an iteratble are truithy
        return all(found)

        