class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        minimun=min(nums)
        maximum=max(nums)
        result=maximum-minimun-2*k
        return max(0,result)