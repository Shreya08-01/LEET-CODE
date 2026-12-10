class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        result=[0]*num_people
        give=1
        i=0
        while candies>0:
            current=min(give,candies)
            result[i]+=current
            candies-=current
            give+=1
            i=(i+1)%num_people
        return result