class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {}    
        for i in range(1, n+1):
            adj[i] = []

        for s,d,w in times:
            adj[s].append((w,d))


        shortest = {}
        minHeap = [(0, k)]

        while minHeap:
            w1, n1 = heapq.heappop(minHeap)

            if n1 in shortest:
                continue

            shortest[n1] = w1
            for w2, n2 in adj[n1]:
                if n2 in shortest:
                    continue
                heapq.heappush(minHeap, (w1 + w2, n2))

        if len(shortest) == n:
            maximum = max([shortest[x] for x in shortest])
            return maximum
        else: 
            return -1
                
        