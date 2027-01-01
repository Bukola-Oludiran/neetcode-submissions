class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = {}

        L = 0
        maxLength = 0
        maxFreq = 0

        for R in range(len(s)):

            counter[s[R]] = 1 + counter.get(s[R], 0)
            maxFreq = max(maxFreq, counter[s[R]])

            while (R-L+1 - maxFreq) > k:
                counter[s[L]] -= 1
                L += 1

            maxLength = max(maxLength, R-L + 1)
        
        return maxLength
        
            
        

        
        


        


        