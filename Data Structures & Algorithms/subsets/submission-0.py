class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res, curr = [],[]
        def helper(idx, nums, curr, res):
            if idx >= len(nums):
                res.append(curr.copy())
                return

            curr.append(nums[idx])
            helper(idx + 1, nums, curr, res)
            curr.pop()

            helper(idx + 1, nums, curr, res)
        helper(0, nums, curr, res)
        return res
        

        