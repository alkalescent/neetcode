class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        lookup = {'(': ')', '{': '}', '[': ']'}
        for c in s:
            if c in lookup:
                stack.append(c)
            elif not (stack and c == lookup[stack.pop()]):
                return False
        return not stack