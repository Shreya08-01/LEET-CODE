class Solution(object):
    def allCellsDistOrder(self, rows, cols, rCenter, cCenter):
        ans=[]
        for r in range(rows):
            for c in range(cols):
                distance=abs(r-rCenter)+abs(c-cCenter)
                ans.append((distance,[r,c]))
        ans.sort()
        return[cell for distance,cell in ans]