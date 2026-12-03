class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def getCounts(s):
            lookup = {}
            for c in s:
                if c in lookup:
                    lookup[c] += 1
                else:
                    lookup[c] = 1
            counts = sorted(list(lookup.items()),key=lambda x: x[0])
            return "".join([f"{count[0]}{count[1]}" for count in counts])

        anagrams = []
        lookup = {}
        for s in strs:
            chars = getCounts(s)
            if chars in lookup:
                lookup[chars].append(s)
            else:
                lookup[chars] = [s]
        return list(lookup.values())