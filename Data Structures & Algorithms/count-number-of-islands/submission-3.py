class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:


        # number of islands
        # find one island and then mark all visited

        if not grid:
            return 0
        rowLen, colLen = len(grid), len(grid[0])
        
        visited = set()
        islands = 0

        def dfs(r,c):
            # base case out of bounds, alr in visited, not land
            if r < 0 or c < 0 or r >= rowLen or c >= colLen or (r,c) in visited or grid[r][c] == "0":
                return 
            
            visited.add((r,c))

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
        
        for row in range(rowLen):
            for col in range(colLen):
                if (row, col) not in visited and grid[row][col] == "1":
                    islands += 1
                    dfs(row, col)
        
        return islands
        



        