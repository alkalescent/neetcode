class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = set()
        cols = set()
        for row, _ in enumerate(matrix):
            for col, item in enumerate(matrix[row]):
                if not item:
                    rows.add(row)
                    cols.add(col)
        
        for row, _ in enumerate(matrix):
            for col, item in enumerate(matrix[row]):
                if row in rows or col in cols:
                    matrix[row][col] = 0