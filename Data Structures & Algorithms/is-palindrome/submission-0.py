class Solution:
    def isPalindrome(self, s: str) -> bool:
        lowercase = s.lower()
        valid = [let for let in lowercase if let.isalnum()]
        start = 0
        stop = len(valid) - 1

        if len(valid) == 1:
            return True
        while stop > start:
            if not valid[start] == valid[stop]:
                return False
            start += 1
            stop -= 1
        return True