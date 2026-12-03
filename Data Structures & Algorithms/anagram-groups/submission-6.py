class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def getCounts(s):
            lookup = {}
            for c in s:
                if c in lookup:
                    lookup[c] += 1
                else:
                    lookup[c] = 1
            # return lookup
            counts = sorted(list(lookup.items()),key=lambda x: x[0])
            return "".join([f"{count[0]}{count[1]}" for count in counts])
        # cache = {}
        # def isAnagram(s1, s2):
        #     if s2 in cache:
        #         return getCounts(s1) == cache[s2]
        #     else:
        #         counts = getCounts(s2)
        #         cache[s2] = counts
        #         return getCounts(s1) == counts
        #     # return getCounts(s1) == getCounts(s2)
        
        # anagrams = []
        # for s in strs:
        #     exists = False
        #     for anagram in anagrams:
        #         if isAnagram(s, anagram[0]):
        #             anagram.append(s)
        #             exists = True
        #             break
        #     if not exists:
        #         anagrams.append([s])
        #         pass
        # return anagrams

        anagrams = []
        lookup = {}
        for s in strs:
            # chars = frozenset(s)
            chars = getCounts(s)
            if chars in lookup:
                lookup[chars].append(s)
            else:
                lookup[chars] = [s]
        return list(lookup.values())


