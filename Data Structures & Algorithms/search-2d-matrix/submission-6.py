class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix) - 1
        cL = 0
        cR = len(matrix) - 1
        rl = 0
        rR = len(matrix[0]) - 1

        while cL <= cR:
            cMid = ((cL + cR) // 2)

            if matrix[cMid][0] < target:
                if matrix[cMid][rR] >= target:
                    break
                cL = cMid + 1
            elif matrix[cMid][0] > target:
                cR = cMid - 1

            else:
                return True

        


        while rl <= rR:

            rMid = (rl + rR) // 2

            if matrix[cMid][rMid] < target:
                rl = rMid + 1

            elif matrix[cMid][rMid] > target:
                rR = rMid - 1
            else:
                return True

        return False



        