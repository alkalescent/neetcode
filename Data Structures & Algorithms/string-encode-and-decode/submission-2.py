class Solution:
    def __init__(self):
        self.sep = "<sep>"

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += s + self.sep
        # return result[:-len(self.sep)]
        return result

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        return s.split(self.sep)[:-1]

    # edge cases:
    # decode(encode([""])) == [""]
    # encode should be 
    # decode(encode([])) == []
    # encode should be 