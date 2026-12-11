class PrefixTree:

    def __init__(self):
        self.tree = {}
        self.lookup = set()

    def insert(self, word: str) -> None:
        tree = self.tree
        for c in word:
            if c not in tree:
                tree[c] = {}
            tree = tree[c]
        self.lookup.add(word)

    def search(self, word: str) -> bool:
        return word in self.lookup
        
    def startsWith(self, prefix: str) -> bool:
        tree = self.tree
        for c in prefix:
            if c not in tree:
                return False
            tree = tree[c]
        return True