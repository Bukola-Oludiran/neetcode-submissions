class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = s.lower()
        valid = [let for let in string if let.isalnum()]
        L = 0
        R = len(valid) - 1

        while L < R:
            if not valid[L] == valid[R]:
                return False
            L += 1
            R -= 1
        return True
