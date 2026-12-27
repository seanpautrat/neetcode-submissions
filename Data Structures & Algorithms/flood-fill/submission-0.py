class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        og = image[sr][sc]
        if og == color:
            return image
        #m = max row length, n = max col length
        m, n = len(image), len(image[0])

        def dfs(r,c):
            #boundary testing so r never negative or greater than row bound + c
            # or if the current cell not equal color to og color value
            if r < 0 or r >= m or c < 0 or c >= n or image[r][c] != og:
                return #return nothing
            image[r][c] = color #if all valid and same starting val as og, set
            #current cell to updated color

            #then visit each adj cell with recursive call, returning nothing if not valid
            # but at least coloring the visited cell w above line if at least current 
            # cell valid
            dfs(r+1, c) #bot
            dfs(r-1, c) #top
            dfs(r, c+1) # right
            dfs(r, c-1) #left
        
        dfs(sr, sc) #start of the recursive call 
        return image