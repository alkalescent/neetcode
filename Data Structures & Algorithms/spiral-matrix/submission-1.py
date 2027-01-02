class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix)
        n = len(matrix[0])
        nums = []
        i = 0
        while len(nums) < m * n:
            div = i // 4
            mod = i % 4
            end = -div if div else None
            offset = div + 1
            if mod == 0:
                nums += matrix[div][div : end]
            elif mod == 1:
                nums += [row[-offset] for row in matrix][offset : end]
            elif mod == 2:
                nums += matrix[-offset][div : -offset][::-1]
            elif mod == 3:
                nums += [row[div] for row in matrix][offset : -offset][::-1]
            i += 1
        return nums