class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        curr, res = [], []

        def helper(idx, curr, res, k, n):
            if len(curr) == k:
                res.append(curr.copy())
                return
            if idx > n:
                return


            for j in range(idx, n + 1):
                curr.append(j)
                helper(j + 1, curr, res, k, n)
                curr.pop()

        helper(1, curr, res, k, n)
        return res
        