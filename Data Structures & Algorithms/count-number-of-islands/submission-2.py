class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        # graphs islands

        # want to find number of islands

        islands = 0
        visited = set()
        rowLen, colLen = len(grid), len(grid[0])

        if not grid:
            return islands
        
        def dfs(row, col):

            # out of bounds
            # or alr in visited
            if row < 0 or col < 0 or row >= rowLen or col >= colLen or (row,col) in visited or grid[row][col] == "0":
                return 
            
            # if not out of bounds and is land attatched
            visited.add((row, col))

            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)

        # go through every position
        for r in range(rowLen):
            for c in range(colLen):
                # is land and havent visited
                if grid[r][c] == "1" and not (r,c) in visited:
                    islands += 1
                    dfs(r,c)

        return islands



        