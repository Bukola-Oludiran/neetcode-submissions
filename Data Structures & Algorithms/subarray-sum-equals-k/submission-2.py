class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixArr = []
        total = 0

        hashmap = {0:1}

        for num in nums:
            total += num
            prefixArr.append(total)

        subArrCount = 0

        for i in range(len(nums)):
            seeking = prefixArr[i] - k

            if seeking in hashmap:
                subArrCount += hashmap[seeking]
            
            if prefixArr[i] in hashmap:
                temp = hashmap[prefixArr[i]] + 1
                hashmap[prefixArr[i]] = temp
            else:
                hashmap[prefixArr[i]] = 1

        return subArrCount

                







                  


            
        