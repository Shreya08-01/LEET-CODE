class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        ans=[]
        for row in matrix:
            count=0
            for num in row:
                if num==1:
                    count += 1
            ans.append(count)
        return ans