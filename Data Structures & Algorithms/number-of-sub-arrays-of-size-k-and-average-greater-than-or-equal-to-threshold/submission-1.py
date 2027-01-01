class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        L = 0
        count = 0
        total = 0


        for R in range(len(arr)+ 1):
            if R-L + 1 > k:
                avg = total/ k
                if avg >= threshold:
                    count += 1
                total -= arr[L]
                L += 1
            
            if R == len(arr):
                break
            
            total += arr[R]
            

        return count
        