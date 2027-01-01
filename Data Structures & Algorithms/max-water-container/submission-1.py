class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxv = 0
        left = 0
        right = len(heights)-1

        while (not (left == right)):
            volume = min(heights[left], heights[right]) * (right-left)
            maxv = max(volume, maxv)

            if (heights[left] < heights[right]):
                left += 1
            else:
                right -= 1

        return maxv
        