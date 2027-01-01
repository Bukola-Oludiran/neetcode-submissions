class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        greatest = -1
        index = len(arr) -1
        outputArr = [0] * len(arr) 

        
        while index >= 0:
            outputArr[index] = greatest
            greatest = max(greatest, arr[index])
            index -= 1

        return outputArr




        