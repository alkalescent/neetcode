class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        rotated = [list(row[::-1]) for row in zip(*matrix)]
        for i, row in enumerate(matrix):
            for j, col in enumerate(row):
                matrix[i][j] = rotated[i][j]