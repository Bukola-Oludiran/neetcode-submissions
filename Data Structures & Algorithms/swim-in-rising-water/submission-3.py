class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        seen = {}
        minHeap = [(grid[0][0], (0,0))]

        time = 0
        MaxR, MaxC = len(grid), len(grid[0])


        while minHeap:
            w1, n1 = heapq.heappop(minHeap)

            r,c = n1

            if grid[r][c] in seen:
                continue


            seen[grid[r][c]] = True


            time = max(time , grid[r][c])
            

            if r == MaxR - 1 and c == MaxC -1:
                break

            if not r == 0:
                nr, nc = r - 1, c
                n2 = grid[nr][nc]
                if not (n2 in seen):
                    heapq.heappush(minHeap,(max(time, grid[nr][nc]), (nr,nc)))

            if not r == MaxR - 1:
                nr, nc = r+1, c
                n2 = grid[nr][nc]
                if not (n2 in seen):
                    heapq.heappush(minHeap,(max(time, grid[nr][nc]), (nr,nc)))

            if not c == 0:
                nr, nc = r, c - 1
                n2 = grid[nr][nc]
                if not (n2 in seen):
                    heapq.heappush(minHeap,(max(time, grid[nr][nc]), (nr,nc)))

            if not c == MaxC -1:
                nr, nc = r, c + 1
                n2 = grid[nr][nc]
                if not (n2 in seen):
                    heapq.heappush(minHeap,(max(time, grid[nr][nc]), (nr,nc)))
        return time

