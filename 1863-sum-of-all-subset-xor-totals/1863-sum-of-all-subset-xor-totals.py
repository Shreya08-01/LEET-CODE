class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        def solve(index,xor_value):
            if index==len(nums):
               return xor_value
            include = solve(index+1,xor_value^nums[index])
            exclude = solve(index+1,xor_value)
            return include+exclude
        return solve(0,0)