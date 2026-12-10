class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        # set root to var
        curr = self.root

        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()
            curr = curr.children[w]
        
        # declare end of word
        curr.endOfWord = True
        

    def search(self, word: str) -> bool:

        curr = self.root
        for w in word:
            if w not in curr.children:
                return False
            curr = curr.children[w]
        
        return curr.endOfWord
        
        

    def startsWith(self, prefix: str) -> bool:

        # remember to move down the trie
        curr = self.root
        for w in prefix:
            if w not in curr.children:
                return False
            curr = curr.children[w]
        
        return True
        
        