class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0
        l = 0
        for r in range(1, len(height), 1):
            #print(height[l], height[r])
            if height[l] < height[r]:
                level = height[l]
                l += 1
                while l < r:
                    water += max(level - height[l], 0)
                    l += 1
        r = len(height)-1
        for l in range(len(height)-2, -1, -1):
            if height[l] >= height[r]:
                level = height[r]
                r -= 1
                while l < r:
                    water += max(level - height[r], 0)
                    r -= 1
        return water
