# Permutations

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array `nums` of distinct integers, return all the possible permutations. You can return the answer in **any order**.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

```

 **Example 2:** 

```
Input: nums = [0,1]
Output: [[0,1],[1,0]]

```

 **Example 3:** 

```
Input: nums = [1]
Output: [[1]]

```

 

 **Constraints:** 

- `1 <= nums.length <= 6`
- `-10 <= nums[i] <= 10`
- All the integers of `nums` are **unique**.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.2 MB (beats 83.78%)  
**Submitted:** 2026-12-19T03:41:04.642Z  

```py
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        permutations = []
        for num in nums:
            if not permutations:
                permutations.append([num])
            else:
                new_permutations = []
                for perm in permutations:
                    for i in range(len(perm)+1):
                        new_permutations.append(perm[:i]+[num]+perm[i:])
                    permutations = new_permutations
        return permutations

```

---

[View on LeetCode](https://leetcode.com/problems/permutations/)