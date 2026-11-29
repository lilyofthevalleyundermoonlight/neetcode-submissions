class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best = 0
        left = 0
        right = len(heights) - 1
        while left < right:
            height = min(heights[left], heights[right])
            area = height * (right - left)
            best = max(best, area)
            if heights[left] == height:
                left += 1
            else:
                right -= 1
        return best