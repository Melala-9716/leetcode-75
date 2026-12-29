class Solution:
    def reverseVowels(self, s: str) -> str:
        new = list(s)
        vowels = "aeiouAEIOU"

        left = 0
        right = len(s) - 1

        while left < right:

            while left < right and new[left] not in vowels:
                left += 1

            while left < right and new[right] not in vowels:
                right -= 1

            new[left], new[right] = new[right], new[left]

            left += 1
            right -= 1

        return "".join(new)