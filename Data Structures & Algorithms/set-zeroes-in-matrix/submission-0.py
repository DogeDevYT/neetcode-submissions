"""
Wait genuinely this might just be simple iteration through our m row and n columns. Lets do it lazily becuase if we do it in teh middle we're just going ot end up marking the whole board.
"""
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zero_coords = []

        m, n = len(matrix), len(matrix[0])

        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == 0:
                    zero_coords.append((row, col))
        
        #now we can already fill our zero rows/cols
        for (r, c) in zero_coords:
            #fill row first
            for j in range(n):
                matrix[r][j] = 0
            
            #fill col
            for i in range(m):
                matrix[i][c] = 0
        