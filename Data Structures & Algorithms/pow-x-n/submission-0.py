class Solution:
    def myPow(self, x: float, n: int) -> float:

        total = x

        if n > 0:
            for i in range(1, n):
                total *= x
        else:
            for i in range(0, -n + 1):
                total /= x

        return total        