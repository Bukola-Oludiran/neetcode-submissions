class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        
        adj = []

        for i in range(n):
            adj.append([])
        
        for i in range(len(edges)):
            sr, de = edges[i]
            adj[sr].append((succProb[i], de))
            adj[de].append((succProb[i], sr))


        if len(adj[start_node]) == 0:
            return 0

        MaxHeap = [(-1, start_node)]
        maxProb = {}
        while MaxHeap:
            w1, n1 = heapq.heappop(MaxHeap)
            w1 = -w1

            if n1 in maxProb and maxProb[n1] >= w1:
                continue

            maxProb[n1] = w1

            if n1 == end_node:
                break

            for w2, n2 in adj[n1]:
                if n2 in maxProb and maxProb[n2] >= w2:
                    continue
                heapq.heappush(MaxHeap, (-(w2 * w1), n2))

            
        if not (end_node in maxProb):
            return 0

        else:
            return maxProb[end_node]

        

                 


            

        
        