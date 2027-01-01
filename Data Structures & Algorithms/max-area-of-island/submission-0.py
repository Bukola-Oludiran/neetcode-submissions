class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            if (min(r, c) < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0):
                return 0

            Area = 1
            grid[r][c] = 0
            Area += dfs(r+1, c)
            Area += dfs(r-1, c)
            Area += dfs(r, c+1)
            Area += dfs(r, c-1)

            return Area

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    area = dfs(i,j)
                    maxArea = max(maxArea, area)

        return maxArea
                        