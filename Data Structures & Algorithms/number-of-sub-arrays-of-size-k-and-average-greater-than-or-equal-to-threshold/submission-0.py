class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        currSum = 0
        count = 0
        L = 0

        for R in range(len(arr) + 1): 
            if (R - L) + 1 > k:
                avg = currSum / k
                if avg >= threshold:
                    count += 1
                currSum -= arr[L]
                L += 1
            
            if R == len(arr):
                break
            currSum += arr[R]

             
            

        return count
        