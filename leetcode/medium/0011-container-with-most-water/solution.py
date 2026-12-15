class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        left = 0
        right = n-1
        max_area = 0
        while left < right:
            h_left = height[left]
            h_right = height[right]
            width = right-left

            if h_left < h_right:
                area = width*h_left
                left += 1
            else:
                area = width*h_right
                right-=1
            if area > max_area:
                max_area = area
        return max_area

        