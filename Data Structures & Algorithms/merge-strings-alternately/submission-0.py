class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l=0
        r=0
        newword=""
        while l<len(word1) and r<len(word2):
            newword+=word1[l]
            newword+=word2[r]
            l+=1
            r+=1
        while l<len(word1):
            newword+=word1[l]
            l+=1
            

        while r<len(word2):
            newword+=word2[r]
            r+=1
        return newword