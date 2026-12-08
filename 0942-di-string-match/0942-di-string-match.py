class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        left=0
        right=len(s)
        ans=[]
        for ch in s:
            if ch=='I':
                ans.append(left)
                left+=1
            else:
                ans.append(right)
                right-=1
        ans.append(left)
        return ans
