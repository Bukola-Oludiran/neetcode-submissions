class Solution:
    def trap(self, height: List[int]) -> int:
        volume = 0

        maxLeft = [0] * len(height)
        maxRight = [0] * len(height)
        maxL = 0
        maxR = 0

        for i in range(len(height)):
            j = -i -1
            maxLeft[i] = maxL
            maxRight[j] = maxR

            maxL = max(maxL, height[i])
            maxR = max(maxR, height[j])

        
        for k in range(len(height)):
            volume += max(min(maxLeft[k], maxRight[k]) - height[k], 0)

        return volume
        
            