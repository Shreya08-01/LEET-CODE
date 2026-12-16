class Solution:
    def projectionArea(self, grid: list[list[int]]) -> int:
       top=0
       front=0
       side=0
       n=len(grid)
       for i in range(n):
        for j in range(n):
            if grid[i][j]>0:
                top+=1
        front += max(grid[i])
       for j in range(n):
           col=0
           for i in range(n):
               col=max(col,grid[i][j])
           side+=col
       return top+front+side 