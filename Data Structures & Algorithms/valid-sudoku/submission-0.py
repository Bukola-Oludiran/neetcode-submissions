class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            memo = {}
            mome = {}
            for j in range(9):
                if board[i][j] in memo:
                    return False
                else:
                    if not board[i][j] == ".":
                        memo[board[i][j]] = 1
                if board[j][i] in mome:
                    return False
                else:
                    if not board[j][i] == ".":
                        mome[board[j][i]] = 1
        for k in range(0,9,3):
            for l in range(0,9,3):
                memo = {}
                for i in range(k,k+3):
                    for j in range(l,l+3):
                        if board[i][j] in memo:
                            return False
                        else:
                            if not board[i][j] == ".":
                                memo[board[i][j]] = 1
        return True 
            