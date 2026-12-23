class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l=0
        r=0
        newword=[]
        while l<len(word1) and r<len(word2):
            newword.append(word1[l])
            newword.append(word2[r])
            l+=1
            r+=1
        newword.append(word1[l:])
        newword.append(word2[r:])
        return "".join(newword)
        