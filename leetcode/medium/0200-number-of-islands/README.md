# Number of Islands

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an `m x n` 2D binary grid `grid` which represents a map of `'1'`s (land) and `'0'`s (water), return *the number of islands*.

An **island** is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

 

Original
Python3
 **Example 1:** 

```
Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1

```

 **Example 2:** 

```
Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3

```

 

 **Constraints:** 

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 300`
- `grid[i][j]` is `'0'` or `'1'`.

## Solution

**Language:** Python  
**Runtime:** 239 ms (beats 77.29%)  
**Memory:** 21.2 MB (beats 96.80%)  
**Submitted:** 2026-12-18T06:04:10.878Z  

```py
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        islands = 0

        def fun(r,c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c]=="0":
                return
            grid[r][c] = "0"

            fun(r-1,c)
            fun(r+1,c)
            fun(r,c-1)
            fun(r,c+1)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j]=="1":
                    islands+=1
                    fun(i,j)

        return islands
```

---

[View on LeetCode](https://leetcode.com/problems/number-of-islands/)