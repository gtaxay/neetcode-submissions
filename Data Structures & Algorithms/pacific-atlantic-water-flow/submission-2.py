class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        # pacific c = 0 or r = 0
        # atlantic c = len(heights) - 1, r = len(heights[0]) - 1

        # dfs 
        # search every part of the grid

        sol = []

        # have two sets of oceans
        pacific = set()
        atlantic = set()

        rowLen, colLen = len(heights), len(heights[0])

        def dfs(r, c, ocean, prevHeight):
            # if out of bounds
            if (c < 0 or r < 0 or r == rowLen or c == colLen or ((r,c) in ocean) or heights[r][c] < prevHeight):
                return
            
            # if it passes all bounds
            ocean.add((r,c))
            dfs(r + 1, c, ocean, heights[r][c])
            dfs(r - 1, c, ocean, heights[r][c])
            dfs(r, c + 1, ocean, heights[r][c])
            dfs(r, c - 1, ocean, heights[r][c])
            
            



                
            

        # get from left and right
        for row in range(rowLen):
            dfs(row, 0, pacific, heights[row][0])
            dfs(row, colLen - 1, atlantic, heights[row][colLen - 1])
        
        for col in range(colLen):
            dfs(0, col, pacific, heights[0][col])
            dfs(rowLen - 1, col, atlantic, heights[rowLen - 1][col])

        # check both lists
        for row in range(rowLen):
            for col in range(colLen):
                if (row, col) in pacific and (row, col) in atlantic:
                    sol.append([row,col])


        return sol


        