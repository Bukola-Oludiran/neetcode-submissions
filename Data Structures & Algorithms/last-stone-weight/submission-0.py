class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        negList = [-x for x in stones]
        heapq.heapify(negList)

        while len(negList) > 1:
            flargest = -heapq.heappop(negList)
            slargest = -heapq.heappop(negList)

            if flargest > slargest:
                flargest = flargest - slargest
                heapq.heappush(negList, -flargest)
            elif slargest > flargest:
                slargest = slargest - flargest
                heapq.heappush(negList, -slargest)

        
        if len(negList) > 0:
            return -negList[0]
        else:
            return 0

        


        