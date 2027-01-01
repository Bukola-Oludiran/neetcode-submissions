class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        memo = {}
        for num in nums:
            t = str(num)
            if t in memo:
                memo[t] += 1
            else:
                memo[t] = 1
        choose = sorted(memo.items(), reverse=True, key= lambda x:x[1])
        return[int(choose[i][0]) for i in range(k)] 