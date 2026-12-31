class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1=set(nums1)
        set2=set(nums2)
        x=set1-set2
        x1=list(x)
        y=set2-set1
        y1=list(y)
        return [x1,y1]
        