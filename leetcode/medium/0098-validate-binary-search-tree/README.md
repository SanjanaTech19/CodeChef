# Validate Binary Search Tree

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given the `root` of a binary tree, *determine if it is a valid binary search tree (BST)*.

A **valid BST** is defined as follows:

- The left subtree of a node contains only nodes with keys  **strictly less than** the node's key.
- The right subtree of a node contains only nodes with keys **strictly greater than** the node's key.
- Both the left and right subtrees must also be binary search trees.

 

 **Example 1:** 

```
Input: root = [2,1,3]
Output: true

```

 **Example 2:** 

```
Input: root = [5,1,4,null,null,3,6]
Output: false
Explanation: The root node's value is 5 but its right child's value is 4.

```

 

 **Constraints:** 

- The number of nodes in the tree is in the range `[1, 104]`.
- `-231 <= Node.val <= 231 - 1`

## Solution

**Language:** Python  
**Runtime:** 2 ms (beats 23.84%)  
**Memory:** 21.1 MB (beats 20.68%)  
**Submitted:** 2026-12-19T06:04:08.279Z  

```py
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(node,low,high):
            if not node:
                return True
            if node.val <= low or node.val >= high:
                return False
            return dfs(node.left , low , node.val) and dfs(node.right , node.val , high)
        return dfs(root,float('-inf'),float('inf'))

```

---

[View on LeetCode](https://leetcode.com/problems/validate-binary-search-tree/)