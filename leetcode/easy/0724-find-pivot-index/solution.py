class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        for i,x in enumerate(nums):
            right = total - left - x
            if left == right:
                return i
                break
            left+=x
        return -1