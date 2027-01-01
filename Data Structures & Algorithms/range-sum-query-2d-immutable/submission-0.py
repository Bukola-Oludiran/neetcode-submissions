class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        arr = []
        prefix = 0

        row = len(matrix)
        col = len(matrix[0])

        for i in range(row):
            colArr = []
            total = 0
            for j in range(col): 
                above = 0 if i == 0 else arr[i-1][j]
                total += matrix[i][j]
                total += above
                colArr.append(total)
                total -= above
            arr.append(colArr)
        self.matrix = arr
        
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
       bottomR = self.matrix[row2][col2]
       Above = 0 if row1 == 0 else self.matrix[row1-1][col2]
       right = 0 if col1 == 0 else self.matrix[row2][col1-1]
       topCorner = 0 if (row1 == 0 or col1 == 0) else self.matrix[row1-1][col1-1]
       total = bottomR - Above - right + topCorner
       return total



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)