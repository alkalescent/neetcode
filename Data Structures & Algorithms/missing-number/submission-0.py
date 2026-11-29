class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        l = len(nums)
        lookup = {n: False for n in range(l + 1)}
        for n in nums:
            lookup[n] = True
        for n, exists in lookup.items():
            if not exists:
                return n