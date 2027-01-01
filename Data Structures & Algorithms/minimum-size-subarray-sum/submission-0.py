class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L = 0
        length = float("inf")
        currSum = 0

        for R in range(len(nums)):
            currSum += nums[R]

            while currSum >= target:
                currSum -= nums[L]
                length = min(length, R - L + 1)
                L+=1
    
        return 0 if length == float("inf") else length


        