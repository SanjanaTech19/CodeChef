class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        start = image[sr][sc]
        if start == color:
            return image
        rows = len(image)
        cols = len(image[0])

        def dfs(r,c):
            if r<0 or r>=rows or c<0 or c>=cols or image[r][c]!=start:
                return
                
            image[r][c]=color

            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)
        dfs(sr,sc)
        return image