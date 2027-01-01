class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hashmap = set()

        for R in nums:
            if R in hashmap:
                return R
            else:
                hashmap.add(R)
        