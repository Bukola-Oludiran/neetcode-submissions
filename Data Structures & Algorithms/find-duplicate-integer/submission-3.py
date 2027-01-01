class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for R in range(len(nums)):
            idx = abs(nums[R]) - 1
            if nums[idx] < 0 :
                return abs(nums[R])
            nums[idx] *= -1

        return -1