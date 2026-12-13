class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        target_freq = n //2
        freq = {}
        for i in nums:
            freq[i] = freq.get(i,0)+1
            if freq[i] > target_freq:
                return i
                break