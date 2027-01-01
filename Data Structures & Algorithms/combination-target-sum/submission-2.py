class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        curr, res, currSum = [], [], 0

        def helper(idx, curr, res, currSum, nums, target):
            if(currSum == target):
                res.append(curr.copy())
                return

            if(idx >= len(nums)):
                return

            currSum += nums[idx]

            if currSum <= target:
                curr.append(nums[idx])
                helper(idx, curr, res, currSum, nums, target)
                curr.pop()
                currSum -= nums[idx]
                while idx + 1 < len(nums) and nums[idx] == nums[idx + 1]:
                    idx += 1       
                
                helper(idx + 1, curr, res, currSum, nums, target)
            else:
                currSum -= nums[idx]
                while idx + 1 < len(nums) and nums[idx] == nums[idx + 1]:
                    idx += 1       
                
                helper(idx + 1, curr, res, currSum, nums, target)


            
           
        helper(0, curr, res, currSum, nums, target)
        return res
         
        