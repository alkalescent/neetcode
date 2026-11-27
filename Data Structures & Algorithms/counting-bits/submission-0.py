class Solution:
    def countBits(self, n: int) -> List[int]:
        def _countBits(i: int) -> int:
            return bin(i).count("1")
        
        return [_countBits(i) for i in range(n+1)]
        
        