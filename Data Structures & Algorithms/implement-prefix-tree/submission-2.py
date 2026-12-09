class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:

        curr = self.root

        for c in word:
            # if the letter is not a child put it there
            if c not in curr.children:
                curr.children[c] = TrieNode()
            
            curr = curr.children[c]

        # after this all the last letter will be the end of the word
        curr.endOfWord = True



    def search(self, word: str) -> bool:

        curr = self.root

        for c in word:
            if c not in curr.children:
                return False
            
            curr = curr.children[c]
        
        # its in path but is it a full word
        return curr.endOfWord
        

    def startsWith(self, prefix: str) -> bool:

        curr = self.root

        for c in prefix:
            if c not in curr.children:
                return False
            curr = curr.children[c]
        
        return True
        
        