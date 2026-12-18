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
            grid[r][c] == "0"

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