class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        Rows, Cols = len(obstacleGrid), len(obstacleGrid[0])


        def dfs(grid, r, c, visit=set(), cache={}):
            if r == Rows or c == Cols:
                return 0
            if grid[r][c] == 1:
                return 0
            if (r,c) in visit:
                return 0
            if (r,c) in cache:
                return cache[(r,c)]
            if r == Rows-1 and c == Cols -1:
                return 1

            visit.add((r,c))
            cache[(r,c)] = dfs(grid, r+1, c, visit, cache) + dfs(grid, r, c+1, visit, cache)
            visit.remove((r,c))
            return cache[(r,c)]


        return dfs(obstacleGrid, 0, 0)