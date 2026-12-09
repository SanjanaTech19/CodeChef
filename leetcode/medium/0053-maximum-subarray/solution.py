class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_value = nums[0]
        current_sum = 0
        for i in range(len(nums)):
            current_sum += nums[i]
            if current_sum < nums[i]:
                current_sum = nums[i]
            
            if current_sum > max_value:
                max_value = current_sum

        return max_value