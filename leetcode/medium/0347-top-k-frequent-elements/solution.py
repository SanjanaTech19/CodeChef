class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for i in nums:
            freq[i] = freq.get(i,0) + 1
        
        buckets = [[] for i in range(len(nums)+1)]

        for num,count in freq.items():
            buckets[count].append(num)
        
        final = []

        for count in range(len(nums),0,-1):
            for nums in buckets[count]:
                final.append(nums)
                if len(final) == k:
                    return final
                    
        return final