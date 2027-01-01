class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) - 1

        smallest = nums[0]
        while low < high:
            mid = (low + high) // 2

            if (nums[mid] >= nums[low]):
                low = mid + 1
                smallest = min(smallest, nums[low])
            else:
                high = mid
    

        
        return min(nums[low], smallest)



        