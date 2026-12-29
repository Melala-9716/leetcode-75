class Solution:
    def reverseWords(self, s: str) -> str:
        new=s.split()
        left=0
        right=len(new)-1
        while left<right:
                new[left], new[right] = new[right], new[left]
                left+=1
                right-=1
        return " ".join(new)