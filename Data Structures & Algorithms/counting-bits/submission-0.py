class Solution:
    def countBits(self, n: int) -> List[int]:
        def noOfBits(num):
            count = 0
            for i in range(32):
                bitmask = 1 << i
                if bitmask & num:
                    count += 1
            return count

        return [ noOfBits(x) for x in range(n+1)] 
        