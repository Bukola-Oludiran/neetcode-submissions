class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefixArr = []
        total = 0

        for num in nums:
            total += num
            prefixArr.append(total)

        for i in range(len(prefixArr)):

            if ((prefixArr[i] - nums[i]) == (prefixArr[len(prefixArr)-1] -prefixArr[i])):
                return i

        return -1
        