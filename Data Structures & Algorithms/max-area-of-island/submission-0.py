class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows,cols = len(grid), len(grid[0])
        visited = set()
        maxIsland = 0


        def dfs(r,c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return 0

            if ((r,c)) in visited:
                return 0

            if grid[r][c] == 0:
                return 0

            else:
                visited.add((r,c))
                return 1 + dfs(r+1 ,c) + dfs(r-1,c) +   dfs(r,c-1) +  dfs(r,c+1)




        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    maxIsland = max(dfs(r,c), maxIsland)
        

        return maxIsland