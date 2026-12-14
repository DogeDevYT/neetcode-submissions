"""
Ok I think the idea here is to basically move our indicies forward so that we
take the lcs(i, j) such that its hte longest common subsequence of index text1[i:] and text2[j:]

i.e

lcs(i, j) = 1 + lcs(i + 1, j + 1) if text1[i] == text2[j] max(lcs(i + 1, j), lcs(i, j + 1))
"""
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        #store lengths of t1 and t2 as m, n respectively
        m, n = len(text1), len(text2)
        #create our 2-d grip memoization for the length of text1 and text2
        #we need to initilize with recursive lcs of -1 becuase 
        memo = [[-1] * n for _ in range(m)]

        def lcs(i, j):
            #if we already reached the end of our string return 0
            if i == m or j == n:
                return 0
            #check to make sure we haven't already memoized this
            if memo[i][j] != -1: 
                return memo[i][j]

            #if both indicies are equal we can just increment both i and j
            if text1[i] == text2[j]:
                memo[i][j] = 1 + lcs(i + 1, j + 1)
            else:
                #now we can recurse on both ends
                memo[i][j] = max(lcs(i + 1, j), lcs(i, j + 1))

            return memo[i][j]

        #mayne i forgot to use my fancy lcs function 
        lcs(0, 0)
        return memo[0][0]
            
