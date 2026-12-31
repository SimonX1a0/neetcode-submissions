class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        mx = 0
        while l < r:
            dist = r - l
            vol = dist * min(heights[l], heights[r])
            mx = max(mx, vol)
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return mx