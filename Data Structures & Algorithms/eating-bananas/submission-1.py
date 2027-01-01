class Solution:
    def canEatAll(self, List, h, k):
        
        t = h
        for num in List:
            t -= math.ceil(num / k)
            if t < 0:
                return False
        return True





    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        low = 1
        high = max(piles)


        while low < high:
            mid = (low + high) // 2

            if(self.canEatAll(piles, h, mid)):
                high = mid
            else:
                low = mid + 1

        return low

        


        