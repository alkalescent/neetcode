class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_chars = {}
        t_chars = {}

        for x in s:
            if x in s_chars:
                s_chars[x] += 1
            else:
                s_chars[x] = 1

        for y in t:
            if y in t_chars:
                t_chars[y] += 1
            else:
                t_chars[y] = 1
        
        return s_chars == t_chars