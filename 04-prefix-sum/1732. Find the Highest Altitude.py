class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        sum=0
        alti=0
        for i in range(len(gain)):
            alti+=gain[i]
            sum=max(sum,alti)
        return sum

        