class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        # base case grid existis
        if not grid:
            return 0

        rowLen, colLen = len(grid), len(grid[0])
        visited = set()
        islands = 0

        def dfs(row, col):
            # stop if water
            # make sure within bounds
            if (row < 0 or col < 0) or (row >= rowLen or col >= colLen) or grid[row][col] == "0" or (row, col) in visited:
                return

            # make sure no repeats
            visited.add((row,col))
            dfs(row, col + 1)
            dfs(row, col - 1)
            dfs(row + 1, col)
            dfs(row - 1, col)
            





        for r in range(rowLen):
            for c in range(colLen):
                if grid[r][c] == "1" and (r,c) not in visited:
                    dfs(r,c)
                    islands += 1
        
        return islands
        