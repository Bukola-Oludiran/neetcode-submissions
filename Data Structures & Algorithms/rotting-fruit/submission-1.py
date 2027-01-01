class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        mintime = 0

        def bfs(start):
            nonlocal ROWS, COLS
            q = deque()
            v = set()
            for item in start:
                q.append(item)
                v.add(item)

            minutes = -1

            while q:
                for i in range(len(q)):
                    r, c = q.popleft()

                    cords = [[1,0], [-1,0], [0,1], [0,-1]]
                    for dr, dc in cords:
                        if (min(r+dr, c+dc) < 0 or r+dr >= ROWS or c+dc >=COLS or (r+dr, c+dc) in v or 
                            grid[r+dr][c+dc] == 0 or
                            grid[r+dr][c+dc] == 2):
                            continue
                        grid[r+dr][c+dc] = 2
                        q.append((r+dr, c+dc))
                        v.add((r+dr, c+dc))
                minutes += 1

            return minutes


        array = []
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    array.append((i,j))

        mintime = max(mintime, bfs(array))

        fresh = 0
        for i in range(ROWS):
            for j in range (COLS):
                if grid[i][j] == 2 or grid[i][j] == 0:
                    continue
                fresh = 1
    
        if fresh == 1:
            return -1

        return mintime

                        








        