class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        lookup = []

        for point in points:
            [x,y] = point
            f = x ** 2
            s = y ** 2
            t = f + s
            a = math.sqrt(t)

            lookup.append([a, x, y])

        heapq.heapify(lookup)
        ans = []

        for i in range(k):
            [a, x, y] = heapq.heappop(lookup)
            ans.append([x,y])
        
        return ans