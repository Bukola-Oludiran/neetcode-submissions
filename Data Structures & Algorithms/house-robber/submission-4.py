class Solution:
    def rob(self, nums: List[int]) -> int:
        listLength = len(nums)
        if listLength == 1:
            return nums[0]
        if listLength == 2:
            return max(nums)


        arr = [0 for i in range(listLength)]
        arr[0] = nums[0]
        arr[1] = max(nums[0], nums[1])

        i = 2
        while i < listLength:
            arr[i] = max(arr[i-1], arr[i-2]+ nums[i])
            i+=1
        
        return arr[-1]
        



            