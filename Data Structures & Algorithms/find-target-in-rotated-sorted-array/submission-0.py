class Solution:
    def minIndex(self, ftup, stup):
        (i, val) = ftup
        (j, val2) = stup

        if val <= val2:
            return i
        else:
            return j


    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        minIndex = 0

        while low < high:
            mid = (low + high) // 2

            if nums[mid] >= nums[low]:
                low = mid + 1
                print(low)
                minIndex = self.minIndex((minIndex, nums[minIndex]), (low, nums[low]))
            else: 
                high = mid

        def helper(arr, start, end, tar):
            if start > end:
                return -1
            
            mid = (start + end) // 2

            if arr[mid] == tar:
                return mid
            elif arr[mid] < tar:
                return helper(arr, mid + 1, end, tar)
            else:
                return helper(arr, start, mid - 1, tar)


        if minIndex == 0:
            return helper(nums, 0, len(nums) - 1, target)
        else: 
            result = [helper(nums, 0, minIndex - 1, target), helper(nums, minIndex, len(nums)- 1, target) ]
            for item in result:
                if item != -1:
                    return item
            return -1
        
            
            
                






        