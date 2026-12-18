"""
ok so since we want to find longest substring that fills our constraints all we need to do is:

take last reported character of each character type as an index, iterate through our characters and repeatedly keep expanding our end until our current parittion is iterated through and completely accounted for and append. repeat until our string is complete as well

1. Build a hashmap storing the last occurrence index of each character.
2. Iterate through the string, maintaining start and end.
3. Continuously expand end to accommodate every encountered character.
4. When i == end, all character constraints within our current partition have been satisfied.
5. Append the partition length, update start, and repeat.
"""
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {c: i for i, c in enumerate(s)}

        result = []
        start, end = 0,0

        for i, c in enumerate(s):
            end = max(end, last[c])

            if i == end:
                result.append(end - start + 1)
                start = i + 1
        return result