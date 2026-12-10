class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        # pacific, atlantic

        # can flow equal or down

        # have two lists of pac and atlantic and see overlaps
        # going away from oceanso must be greater

        pacific, atlantic = set(), set()
        rowLen, colLen = len(heights), len(heights[0])

        def helper(r, c, ocean, prevHeight):
            if r < 0 or c < 0 or r >= rowLen or c >= colLen or (r,c) in ocean or heights[r][c] < prevHeight:
                return
            
            # if it passes those test
            ocean.add((r,c))

            helper(r + 1, c, ocean, heights[r][c])
            helper(r - 1, c, ocean, heights[r][c])
            helper(r, c + 1, ocean, heights[r][c])
            helper(r, c - 1, ocean, heights[r][c])





        for row in range(rowLen):
            # start with its own value
            helper(row, 0, pacific, heights[row][0])
            helper(row, colLen - 1, atlantic, heights[row][colLen - 1])
        
        for col in range(colLen):
            # start with its own value
            helper(0, col, pacific, heights[0][col])
            helper(rowLen - 1, col, atlantic, heights[rowLen - 1][col])

        total = []
        for row in range(rowLen):
            for col in range(colLen):
                if (row, col) in pacific and (row, col) in atlantic:
                    total.append((row,col))
        
        return total




        