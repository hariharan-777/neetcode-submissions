class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def bfs(i,j):
            d=[[1,0],[-1,0],[0,1],[0,-1]]
            for x,y in d:
                if 0<=i+x<len(grid) and 0<=j+y<len(grid[0]) and grid[i+x][j+y]=="1":
                    grid[i+x][j+y]="0"
                    bfs(i+x,j+y)
            return
        res=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=="1":
                    grid[i][j]="0"
                    res+=1
                    bfs(i,j)
        return res
