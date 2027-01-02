class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        given a 2d array of '1's and '0's where 0 is water and 1 is land
        return number of islands in the 2d array

        an island being land connected hori or vert and surr by water
        assume anything outside the grid is water

        grid will not be empty
        not a square*
        wont have other values than 0 or 1

        approaches:
            dfs through the 2d grid
            need double for loop to find all unvisited islands
            start dfs when we find a 1 and add all 1s to visited
            dont visit if water or out of bounds or alr visited
        """

        visited = set() #stores (i,j) of land
        answer = 0
        def dfs(x,y):
            if x < 0 or y < 0 or x >= len(grid) or y >= len(grid[0]) or (x,y) in visited or grid[x][y] == '0':
                return
            visited.add((x,y))
            dfs(x+1,y)
            dfs(x-1,y)
            dfs(x,y+1)
            dfs(x,y-1)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' and (i,j) not in visited:
                    dfs(i,j)
                    answer+=1
        
        return answer
