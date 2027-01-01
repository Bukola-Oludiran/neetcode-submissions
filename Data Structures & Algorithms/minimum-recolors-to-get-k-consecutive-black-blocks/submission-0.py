class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        minRec = float("inf")
        rec = 0
        L = 0

        for R in range(len(blocks) + 1):
            if (R-L + 1) > k:
                minRec = min(minRec, rec)
                if blocks[L] == 'W':
                    rec -= 1
                L += 1

            if R == len(blocks):
                break
                
            if blocks[R] == 'W':
                rec += 1
            
        return minRec
            
            
            

                


      
            
        