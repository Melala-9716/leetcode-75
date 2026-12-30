class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels="aieou"
        count=0
        for i in s[:k]:
            if i in vowels:
                count +=1
        max_count=count
        for right in range(k,len(s)):
             if s[right-k] in vowels:
                count-=1
             if s[right] in vowels:
                count+=1
             max_count=max(max_count,count)
        return max_count

        