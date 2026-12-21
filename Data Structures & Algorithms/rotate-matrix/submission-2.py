class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # 1 2 3        7 4 1
        # 4 5 6   ->   8 5 2
        # 7 8 9        9 6 3
        # first row becomes last col
        # middle row becomes middle col
        # last row becomes first col
        # n = len(matrix)
        # left = n ** 2
        # curr = 0
        # i = 0

        # while curr <= left:
        #     idx 
        # print(n)
        # mat = [n * []]
        # print(mat)
        rotated = [list(row[::-1]) for row in zip(*matrix)]
        for i, row in enumerate(matrix):
            for j, col in enumerate(matrix[i]):
                matrix[i][j] = rotated[i][j]