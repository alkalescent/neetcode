class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lookup = {}
        for idx, num in enumerate(nums):
            if num in lookup:
                lookup[num] = lookup[num] + [idx]
            else:
                lookup[num] = [idx]

        for idx, num in enumerate(nums):
            cands = target - num
            if cands in lookup:
                for cand in lookup[cands]:
                    if cand != idx:
                        return [idx, cand]
                    

        