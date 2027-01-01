class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        let = sorted(nums)
        x = len(nums)
        sol = []

        for i in range(x-2):

            # if i > 0 and nums[i] == nums[i - 1]:
            #     continue

            start = i + 1
            stop = x - 1

            while start < stop:
                tot = let[i] + let[start] + let[stop]
                if tot == 0:
                    add = [let[i],let[start],let[stop]]
                    if not add in sol:
                        sol.append(add)
                    # while start < stop and nums[start] == nums[start + 1]:
                    #     start += 1
                    # while start < stop and nums[stop] == nums[stop - 1]:
                    #     stop -= 1
                    start += 1
                    stop -= 1
                elif tot > 0:
                    stop -= 1
                else:
                    start += 1

        return sol
        