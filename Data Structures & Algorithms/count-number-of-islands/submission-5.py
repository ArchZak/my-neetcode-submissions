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
            bfs through the 2d grid
            need double for loop to find all unvisited islands
            start bfs when we find a 1 and add it to queue
            then normal bfs where add all neighbors and traverse + visited
        """

        visited = set() #stores (i,j) of land
        answer = 0
        DIRECTIONS = [(1,0),(-1,0),(0,1),(0,-1)]
        def bfs(x,y):
            queue = deque([(x,y)])
            while queue:
                curr = queue.popleft()
                for dx, dy in DIRECTIONS:
                    currx, curry = curr[0]+dx, curr[1]+dy
                    if currx < 0 or curry < 0 or currx >= len(grid) or curry >= len(grid[0]) or (currx,curry) in visited or grid[currx][curry] == '0':
                        continue
                    else:
                        visited.add((currx, curry))
                        queue.append((currx, curry))

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' and (i,j) not in visited:
                    bfs(i,j)
                    answer+=1
        
        return answer
