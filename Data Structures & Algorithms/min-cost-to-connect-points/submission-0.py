class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        def manHattanDistance( p1, p2):
            x1, y1 = p1
            x2, y2 = p2

            tx = abs(x1-x2)
            ty = abs(y1-y2)

            return tx + ty


        adj = []

        for _ in points:
            adj.append([])

        for i in range(len(points)):
            for j in range(i, len(points)):
                weight = manHattanDistance(points[i], points[j])

                adj[i].append((weight, i, j))
                adj[j].append((weight, j, i))

        visit = {}

        minHeap = []

        for w,s,d in adj[0]:
            heapq.heappush(minHeap, (w,s,d))

        cost = 0

        while len(visit) < len(points):

            w1, s1, d1 = heapq.heappop(minHeap)

            if d1 in visit:
                continue

            cost += w1
            visit[d1] = True

            for w2, s2, d2 in adj[d1]:
                if d2 in visit:
                    continue

                heapq.heappush(minHeap, (w2,s2,d2))


        return cost











        