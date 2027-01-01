class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(index, nums, cache):
            if index >= len(nums):
                return 0
            if index in cache:
                return cache[index]
            
            val1 = nums[index] + helper(index + 2, nums, cache)
            val2 = helper(index + 1, nums, cache)

            cache[index] = max(val1, val2)
            return cache[index]
        
        return helper(0, nums, {})
        



            