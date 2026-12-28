class Solution:

         def mergeAlternately(self, word1: str, word2: str):
            wordmerges=""
            for i in range(0,min(len(word1),len(word2))):
                wordmerges+=word1[i]
                wordmerges+=word2[i]
            wordmerges+=word1[min(len(word1),len(word2)):]
            wordmerges+=word2[min(len(word1),len(word2)):]
            return wordmerges
                    
        