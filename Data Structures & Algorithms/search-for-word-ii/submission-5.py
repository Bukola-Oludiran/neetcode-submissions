class TrieNode: 
    def __init__(self):
        self.children = {}
        self.endsWord = False
        self.word = '#'
        
    

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, value):
        curr = self.root
        for c in value:
            if not (c in curr.children):
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endsWord = True
        curr.word = value




class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        myTrie = Trie()
        for word in words:
            myTrie.insert(word)

        foundWords = []

        def matDFS(Trie, maxRows, maxCols, R, C,):
            if R > maxRows or C > maxCols or R < 0 or C < 0:
                return
            curletter = board[R][C]

            if curletter == '#':
                return
               
                

            if curletter in Trie.children:
                currentTrie = Trie.children[curletter]
                board[R][C] = '#'

                if currentTrie.endsWord:
                    currentTrie.endsWord = False
                    foundWords.append(currentTrie.word)     
                
                matDFS(currentTrie, maxRows, maxCols, R-1, C)
                matDFS(currentTrie, maxRows, maxCols, R+1, C)
                matDFS(currentTrie, maxRows, maxCols, R, C+1)
                matDFS(currentTrie, maxRows, maxCols, R, C-1)

                board[R][C] = curletter

        rows = len(board)
        cols = len(board[0])

        for i in range(rows):
            for j in range(cols):
                matDFS(myTrie.root, rows-1, cols-1, i,j)


        return [w for w in set(foundWords)]


            



        
            




        