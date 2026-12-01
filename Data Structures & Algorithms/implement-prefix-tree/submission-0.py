class TrieNode:
    def __init__(self):
        self.children = {}  # hash map
        self.endOfWord = False


class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root
        for ch in word:
            if ch not in current.children:
                current.children[ch] = TrieNode()  # create new node
            current = current.children[ch]  # move to the next node
        current.endOfWord = True  # mark end of word

    def search(self, word: str) -> bool:
        current = self.root
        for ch in word:
            if ch not in current.children:
                return False  # return immidiately
            current = current.children[ch]
        return current.endOfWord

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for ch in prefix:
            if ch not in current.children:
                return False  # return immidiately
            current = current.children[ch]
        return True  # if every ch found at this point
