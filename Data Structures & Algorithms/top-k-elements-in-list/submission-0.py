class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        maxs = []
        lookup = {}
        for n in nums:
            if n in lookup:
                lookup[n] += 1
            else:
                lookup[n] = 1

        for i in range(k):
            max_n = 0
            max_v = 0
            for n, v in lookup.items():
                if v > max_v:
                    max_n = n
                    max_v = v
            del lookup[max_n]
            maxs.append(max_n)
        return maxs

        