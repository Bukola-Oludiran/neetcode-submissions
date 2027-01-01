class Solution:
    def maxArea(self, heights: List[int]) -> int:
        arr = []
        for i in range(len(heights)):
            for j in range(i+1, len(heights)):
                volume = min(heights[i], heights[j]) * (j-i)
                arr.append(volume)
        return max(arr)
        