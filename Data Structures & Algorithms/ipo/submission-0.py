class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        maxheap = []
        minheap = []
        profit = w


        for i in range(len(capital)):
            if w >= capital[i]:
                heapq.heappush(maxheap, -1 * profits[i])
            else:
                heapq.heappush(minheap, (capital[i], i))


        for _ in range(k):
            if maxheap:
                profit += (-1 * heapq.heappop(maxheap))

                while minheap and minheap[0][0] <= profit:
                    (val, idx) = heapq.heappop(minheap)
                    heapq.heappush(maxheap, (-1 * profits[idx]))

        return profit


                

