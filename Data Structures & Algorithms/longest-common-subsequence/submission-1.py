class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        Rows, Cols = len(text1), len(text2)

        grid = [[0]*Cols for i in range(Rows) ]


        for i in range(Rows):
            for j in range(Cols):
                if text1[i] == text2[j]:
                    grid[i][j] = 1

        def dfs(grid, r, c, cache={}):
            if r == Rows or c == Cols:
                return 0
            if (r,c) in cache:
                return cache[(r,c)]

            count = 0
            if grid[r][c] == 1:
                count += 1
                count += dfs(grid, r+1, c+1, cache)
            else:
                count += max(dfs(grid, r+1, c, cache), dfs(grid, r, c+1, cache))
            cache[(r,c)] = count
            return count

        return dfs(grid, 0, 0)


        
        