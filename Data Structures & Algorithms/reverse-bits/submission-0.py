class Solution:
    def reverseBits(self, n: int) -> int:
        reverse = 0

        for i in range(32):
            index = 31 - i
            bitAtI = ((n >> i) & 1)
            bitmask = 1 << index
            if bitAtI == 1:
                reverse |= bitmask
        return reverse