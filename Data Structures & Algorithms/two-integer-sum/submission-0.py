class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memo = {}
        for i in range(len(nums)):
            search = target - nums[i]
            if str(search) in memo:
                return [memo[str(search)], i]
            memo[str(nums[i])] = i
        return -1