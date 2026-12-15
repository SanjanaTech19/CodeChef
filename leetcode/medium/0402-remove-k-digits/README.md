# Remove K Digits

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given string num representing a non-negative integer `num`, and an integer `k`, return  *the smallest possible integer after removing*  `k`  *digits from*  `num`.

 

Original
Python3
 **Example 1:** 

```
Input: num = "1432219", k = 3
Output: "1219"
Explanation: Remove the three digits 4, 3, and 2 to form the new number 1219 which is the smallest.

```

 **Example 2:** 

```
Input: num = "10200", k = 1
Output: "200"
Explanation: Remove the leading 1 and the number is 200. Note that the output must not contain leading zeroes.

```

 **Example 3:** 

```
Input: num = "10", k = 2
Output: "0"
Explanation: Remove all the digits from the number and it is left with nothing which is 0.

```

 

 **Constraints:** 

- 1 <= k <= num.length <= 105
- num consists of only digits.
- num does not have any leading zeros except for the zero itself.

## Solution

**Language:** Python  
**Runtime:** 21 ms (beats 52.01%)  
**Memory:** 21.3 MB (beats 8.28%)  
**Submitted:** 2026-12-15T09:23:48.533Z  

```py
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        lst = list(num)
        stack = []

        for num in lst:
            while stack and k>0 and num < stack[-1]:
                stack.pop()
                k-=1
            stack.append(num)
        if k > 0:
            stack = stack[:-k]
        result = "".join(stack).lstrip('0') or '0'
        return result
```

---

[View on LeetCode](https://leetcode.com/problems/remove-k-digits/)