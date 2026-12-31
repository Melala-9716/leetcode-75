class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        set1=set(word1)
        set2=set(word2)
        if set1 !=set2:
            return False
        count1={}
        count2={}
        for i in word1:
            count1[i]=count1.get(i,0)+1
        for i in word2:
            count2[i]=count2.get(i,0)+1
        return sorted(count1.values())==sorted(count2.values())
        
        