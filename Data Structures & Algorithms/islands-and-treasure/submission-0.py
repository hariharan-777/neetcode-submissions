class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        d=[[1,0],[-1,0],[0,1],[0,-1]]
        k=2**31 -1 
        q=deque([])
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==0:
                    q.append([i,j])
        while q:
            i,j = q.popleft()
            for x,y in d:
                if 0<=i+x<len(grid) and 0<=y+j<len(grid[0]) and grid[i+x][y+j]==k:
                    grid[i+x][y+j]=grid[i][j]+1
                    q.append([i+x,j+y])
            

        