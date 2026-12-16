"""
Wait I got it, if we treat each traversal like carving a turkey we just need to edit hte boundaries of each edge while after we finish traversing:

initial boundaries:

top = 0, bottom = len(matrix) - 1, left = 0, right = len(matrix[0]) - 1

right -> top += 1
down -> right -= 1
left -> bottom -= 1
up -> left += 1
"""
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        #use a list to store our print ordering
        result = []

        #intial orderings
        top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            #traverse right
            for c in range(left, right + 1):
                result.append(matrix[top][c])
            
            top += 1
            #traverse down
            for c in range(top, bottom + 1):
                result.append(matrix[c][right])

            right -= 1
            
            #check to make sure a valid, traversible rectangle still exists
            if top > bottom or left > right:
                break

            
            #traverse left
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])

            bottom -= 1
            #traverse up
            for c in range(bottom, top - 1, -1):
                result.append(matrix[c][left])
            
            left += 1
        return result