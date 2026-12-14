# Top K Frequent Elements

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums` and an integer `k`, return  *the*  `k`  *most frequent elements*. You may return the answer in  **any order**.

 

Original
Python3
 **Example 1:** 

 **Input:**  nums = [1,1,1,2,2,3], k = 2

 **Output:**  [1,2]

 **Example 2:** 

 **Input:**  nums = [1], k = 1

 **Output:**  [1]

 **Example 3:** 

 **Input:**  nums = [1,2,1,2,1,2,3,1,3,2], k = 2

 **Output:**  [1,2]

 

 **Constraints:** 

- 1 <= nums.length <= 105
- -104 <= nums[i] <= 104
- k is in the range [1, the number of unique elements in the array].
- It is guaranteed that the answer is unique.

 

 **Follow up:**  Your algorithm's time complexity must be better than `O(n log n)`, where n is the array's size.

## Solution

**Language:** Python  
**Runtime:** 10 ms (beats 28.57%)  
**Memory:** 24.6 MB (beats 20.26%)  
**Submitted:** 2026-12-14T03:01:50.783Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/top-k-frequent-elements/)