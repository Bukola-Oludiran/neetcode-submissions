class NumArray:

    def __init__(self, nums: List[int]):
        arr = []
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            arr.append(total)
        self.nums = arr  

    def sumRange(self, left: int, right: int) -> int:
        leftnum = 0 if left == 0 else self.nums[left - 1]
        rightNum = self.nums[right]

        return(rightNum - leftnum)

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)