class TrieNode:

    def __init__(self):
        self.children = {}
        self.endsWord = False



class WordDictionary:

    def __init__(self):
        self.dictionary = TrieNode()
        
    def addWord(self, word: str) -> None:
        curr = self.dictionary
        for c in word: 
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endsWord = True
        
    def search(self, word: str) -> bool:
        root = self.dictionary

        def treeSearch(root, query): 
            curr = root

            for i in range(len(query)):
                if query[i] == ".":  
                    for h in curr.children:
                        if treeSearch(curr.children[h], query[i+1:]):
                            return True
                    return False
                else:
                    if query[i] not in curr.children:
                        return False
                    curr = curr.children[query[i]]
            return curr.endsWord

        return treeSearch(root, word)
            




        
            
        
