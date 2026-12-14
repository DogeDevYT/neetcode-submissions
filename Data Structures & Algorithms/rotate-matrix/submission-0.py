"""
wait I think teh method here to reverse ordering on rows and then reverse
rows/cols for each cell in upper triangular part
"""
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        #1. reverse rows
        m, n = len(matrix), len(matrix[0])

        for i in range(m // 2):
            #use swap operator to swap rows
            matrix[i], matrix[m - i - 1] = matrix[m - i - 1], matrix[i]
        
        # 2. transpose by reversing cols/rows only in upper triangular part
        #since we have square matrix

        #transpose main diagonal included up
        for i in range(m):
            for j in range(i, m):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]


