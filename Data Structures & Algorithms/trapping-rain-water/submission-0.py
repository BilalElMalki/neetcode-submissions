class Solution:
    def trap(self, height: List[int]) -> int:
        L = 0
        R = len(height) - 1
        leftMax = 0
        rightMax = 0
        water = 0

        while L < R:
            if height[L] < height[R]:
                if height[L] >= leftMax:
                    leftMax = height[L]
                else:
                    water += leftMax - height[L]
                L += 1
            else:
                if height[R] >= rightMax:
                    rightMax = height[R]
                else:
                    water += rightMax - height[R]
                R -= 1

        return water