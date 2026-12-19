"""
Ok I think this is basically just lcs again but with a slight difference in that the decision at each point is either delete, insert, or replace

dp(i, j) = minimum edits to convert word1[i:] into word2[j:] = 1 + min(replace, delete, insert)

replace(i + 1, j+1) - consume both characters
delete(i + 1, j) - consume a character from word1
insert(i, j + 1) - consume  acharacter from word2

wait in our base cases we need to remember 

if i == m: return n - j
if j == n: return m - i 

because our minimum edit distance then is deletions (word1 too long) or additions (word1 too short)

also if we have the same character we just need to increment both characters and not add to our edit distance
"""
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        #create a memo of our min edit distance at each point to speed up computation
        memo = [[-1] * n for _ in range(m)]

        def dp(i, j):
            #touch our base cases first
            if i == m:
                #if word1 is too short
                return n - j
            elif j == n:
                #if word1 is too long
                return m - i
            
            #check to make sure we dont repeat work we've already memoized
            if memo[i][j] != -1:
                return memo[i][j]
            
            #check to make sure we dont have matching characters (i.e. require no edits)
            if word1[i] == word2[j]:
                memo[i][j] = dp(i + 1, j + 1)
            else:
                replace = dp(i + 1, j + 1)
                delete = dp(i + 1, j)
                insert = dp(i, j + 1)

                memo[i][j] = 1 + min(replace, delete, insert)
            return memo[i][j]
        return dp(0, 0)