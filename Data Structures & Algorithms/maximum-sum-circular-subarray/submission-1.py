class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        currMax = 0
        currMin = 0

        totalMax = nums[0]
        totalMin = nums[0]
        total = 0

        for num in nums:
            currMax = max(0, currMax) + num
            currMin = min(num, currMin + num)

            total += num

            totalMax = max(currMax, totalMax)
            totalMin = min(currMin, totalMin)

        
        if totalMax < 0:
            return totalMax
        else:
            return max(totalMax, total - totalMin)


        