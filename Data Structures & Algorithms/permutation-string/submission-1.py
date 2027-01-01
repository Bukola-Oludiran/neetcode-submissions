class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        let1 = [0] * 26
        let2 = [0] * 26

        for char in s1:
            let1[ord(char) - 97] += 1

        k = len(s1)

        L = 0
        R = 0

        for R in range(len(s2)):
            let2[ord(s2[R]) - 97] += 1
            if R-L+1 > k:
                let2[ord(s2[L]) -97] -= 1
                L += 1
            
            if let1 == let2:
                return True

        return False
            
            
            
            



        
            
            


             
            

        