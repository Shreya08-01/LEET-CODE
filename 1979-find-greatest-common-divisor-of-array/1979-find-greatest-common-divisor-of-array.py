class Solution:
    def findGCD(self, nums: list[int]) -> int:
        minimum=min(nums)
        maximum=max(nums)
        while minimum!=0:
            maximum, minimum = minimum, maximum % minimum
        return maximum