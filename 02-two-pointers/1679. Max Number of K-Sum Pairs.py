class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        left=0
        right=len(nums)-1
        new=sorted(nums)
        count=0
        while left<right:
            sum=new[left]+new[right]
            if sum == k:
                count+=1
                left += 1
                right -= 1
            elif sum>k:
                right-=1
            else:
                left+=1
        return count



        