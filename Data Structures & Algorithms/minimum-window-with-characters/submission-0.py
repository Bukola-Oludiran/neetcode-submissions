class Solution:
    def minWindow(self, s: str, t: str) -> str:
        hashtable = {}

        for i in t:
            hashtable[i] = 1 + hashtable.get(i,0)
        L = 0

        shortest = float('inf')
        minString = ""
        window = {}

        has, need = 0, len(hashtable)
        for R in range(len(s)):
            window[s[R]] = window.get(s[R], 0) + 1

            if s[R] in hashtable and hashtable[s[R]] == window[s[R]]:
                has += 1

            while has == need:
                if shortest > R-L + 1:
                    shortest = R-L + 1
                    minString = s[L:R+1]
                window[s[L]] -= 1

                if s[L] in hashtable and hashtable[s[L]] > window[s[L]]:
                    has -= 1
                L += 1
            
        return minString

            
        

        