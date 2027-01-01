class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        items = set(nums)
        longest = 0
        
        for i in items:
            if not (i - 1) in items:
                count = 1
                while (i + count) in items:
                    count += 1
                longest = max(longest, count)
        return longest
