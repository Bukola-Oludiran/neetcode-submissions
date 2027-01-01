class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res, curr = [],[]
        val = sorted(nums)

        def helper(idx, nums, curr, res):
            if idx >= len(nums):
                res.append(curr.copy())
                return

            curr.append(nums[idx])
            helper(idx + 1, nums, curr, res)
            curr.pop()

            while idx + 1 < len(nums) and nums[idx] == nums[idx + 1]:
                idx += 1

            helper(idx + 1, nums, curr, res)

        helper(0, val, curr, res)

        return res

        