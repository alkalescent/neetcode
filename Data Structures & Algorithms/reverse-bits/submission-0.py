class Solution:
    def reverseBits(self, n: int) -> int:
        rev = bin(n)[::-1][:-2]
        padding = rev + (32 - len(rev)) * "0"
        return int(padding, 2)