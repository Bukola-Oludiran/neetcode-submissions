class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res, curr, used = [], [], [False] * len(nums)
        nums.sort()

        def helper():
            if len(curr) == len(nums):
                res.append(curr.copy())
                return



            for i in range(len(nums)):

                if used[i]:
                    continue

                if i - 1 >= 0 and nums[i-1] == nums[i] and not used[i-1]:
                    continue


                used[i] = True
                curr.append(nums[i])
                helper()
                curr.pop()
                used[i] = False
        helper()
        return res
                
       

        

            

        

        
        