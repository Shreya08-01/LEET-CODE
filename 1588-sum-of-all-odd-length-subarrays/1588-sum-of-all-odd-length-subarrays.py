class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        total=0
        n=len(arr)
        for i in range(n):
            for j in range(i,n):
                subarray = arr[i:j+1]
                if len(subarray)%2!=0:
                    total+=sum(subarray)
        return total