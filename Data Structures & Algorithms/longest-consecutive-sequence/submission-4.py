class UnionFind:
    def __init__(self, arr):
        self.par = {}
        self.rank = {}

        for item in arr:
            self.par[item] = item
            self.rank[item] = 1

    def find(self, n):

        if n != self.par[n]:
            self.par[n] = self.find(self.par[n])
        return self.par[n]


    def union(self, n, m):

        p1, p2 = self.find(n), self.find(m)
         
        if p1 == p2:
            return False
        
        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
        elif self.rank[p2] > self.rank[p1]:
            self.par[p1] = p2

        else:
            self.par[p2] = p1 
            self.rank[p1] += 1
        return True


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unioner = UnionFind(nums)

        for num in nums:
            if num+1 in unioner.par:
                unioner.union(num, num+1)


        maximum = 0
        seen = {}

        for item in unioner.par:
            par = unioner.find(item)

            if not (par in seen):
                seen[par] = 1
            else:
                seen[par] += 1


        for key in seen:
            maximum = max(maximum, seen[key])

        return maximum
                

        #Alternate solution
        # items = set(nums)
        # longest = 0
        
        # for i in items:
        #     if not (i - 1) in items:
        #         count = 1
        #         while (i + count) in items:
        #             count += 1
        #         longest = max(longest, count)
        # return longest
