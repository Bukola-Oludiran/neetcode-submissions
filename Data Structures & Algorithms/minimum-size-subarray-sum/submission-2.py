class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L = 0
        totalSum = 0
        minLength = len(nums) + 1

        for R in range(len(nums)):
            totalSum += nums[R]      
            while totalSum >= target:
                totalSum -= nums[L]
                minLength = min(minLength, R-L +1)
                L += 1
            
                  
        return 0 if minLength == len(nums)+1 else minLength

        