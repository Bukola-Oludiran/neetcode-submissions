class Solution:
    def validPalindrome(self, s: str) -> bool:
        L = 0
        R = len(s) - 1
       

        def isPalindrome(l, r):
            while l < r:
                if not s[l] == s[r]:
                    return False
                l += 1
                r -= 1
            return True

        while L < R:

            if not s[L] == s[R]:
                return isPalindrome(L+1, R) or isPalindrome(L, R-1)

            L += 1
            R -= 1

        return True





        