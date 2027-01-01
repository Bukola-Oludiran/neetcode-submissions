class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        suffix = [1]
        for i in range(len(nums)-2 ,-1, -1):
            suffix.insert(0, suffix[0] * nums[i+1])
        prefix = [1]
        for j in range(len(nums)-1):
            prefix.append(nums[j] * prefix[j])
        
        return[suffix[k]*prefix[k] for k in range(len(nums))]