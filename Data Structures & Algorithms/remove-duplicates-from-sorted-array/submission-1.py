class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        #when dealing with static arrays, use a while loop to iterate
        L = 1
        count = 1

        for R in range(1,len(nums)):
            if nums[R] != nums[R-1]:
                nums[L] = nums [R]
                L += 1
                count += 1

        return count


        


                
        

                    
        