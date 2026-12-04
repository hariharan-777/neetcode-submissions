class Solution:
    def shortestDistance(self, grid: List[List[int]]) -> int:
        dir=[[0,1],[1,0],[-1,0],[0,-1]]
        tb=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    tb+=1

        ans=float('inf')
        def bfs(l,visited):
            v=0
            n=0
            b=0
            while (l):
                nl=[]
                while l:
                    t=l.pop()
                    if grid[t[0]][t[1]]==1:
                        b+=1
                        v+=n
                    if grid[t[0]][t[1]]:
                        continue
                    for (i,j) in dir:
                        x=t[0]+i
                        y=t[1]+j
                        if x<0 or x>=len(grid) or y<0 or y>=len(grid[0]):
                            continue
                        if (x,y) not in visited:
                            nl.append((x,y))
                            visited.add((x,y))
                n+=1
                l=nl[:]
            return v if b==tb else float('inf')
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                visited=set()
                visited.add((i,j))
                if not (grid[i][j]):
                    ans=min(ans,bfs([(i,j)],visited))
        return ans if ans<float('inf') else -1