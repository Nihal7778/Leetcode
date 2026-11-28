class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        m = len(image)
        n = len(image[0])

        original_color = image[sr][sc]

        if original_color == color:
            return image



        directions = [(1,0),(-1,0),(0,1),(0,-1)]


        def dfs(r,c):
            image[r][c] = color

            for dr,dc in directions:
                nr = r+dr
                nc = c+dc


                if 0<=nr<m and 0<=nc<n and image[nr][nc]== original_color:
                    dfs(nr,nc)

        dfs(sr,sc)

        return image

