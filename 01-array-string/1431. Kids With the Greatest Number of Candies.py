class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies=max(candies)
        boleAN=[]

        for i in candies:
            if(i+extraCandies)>= max_candies:
                boleAN.append(True)
            else:
                boleAN.append(False)
        return boleAN