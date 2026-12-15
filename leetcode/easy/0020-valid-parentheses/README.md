# Valid Parentheses

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.

An input string is valid if:

- Open brackets must be closed by the same type of brackets.
- Open brackets must be closed in the correct order.
- Every close bracket has a corresponding open bracket of the same type.

 

Original
Python3
 **Example 1:** 

 **Input:**  s = "()"

 **Output:**  true

 **Example 2:** 

 **Input:**  s = "()[]{}"

 **Output:**  true

 **Example 3:** 

 **Input:**  s = "(]"

 **Output:**  false

 **Example 4:** 

 **Input:**  s = "([])"

 **Output:**  true

 **Example 5:** 

 **Input:**  s = "([)]"

 **Output:**  false

 

 **Constraints:** 

- 1 <= s.length <= 104
- s consists of parentheses only '()[]{}'.

## Solution

**Language:** Python  
**Runtime:** 0 ms  
**Memory:** 19.2 MB  
**Submitted:** 2026-12-15T08:52:18.025Z  

```py
class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s)%2!=0:
            return False
        else:
            
            mapping = {")": "(", "}": "{", "]": "["}
            stack = []

            for i in s:
                if i in mapping:
                    top = stack.pop()
                    if mapping[i] != top:
                        return False
                        break
                else:
                    stack.append(i)
            return (len(stack)==0)



```

---

[View on LeetCode](https://leetcode.com/problems/valid-parentheses/)