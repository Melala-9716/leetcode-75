class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        new=[]
        product=1
        for i in range(len(nums)):
            new.append(product)
            product *=nums[i]
        product =1
        for i in range(len(nums) -1,-1,-1):
            new[i]*=product
            product *= nums[i]
        return new
