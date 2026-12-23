class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)==0:
            return 0
        mydict={}
        length=1
        maxlength=0
        mydict[s[0]]=0
        pointer=0
        for i in range(1,len(s)):
            if s[i] in mydict and mydict[s[i]]>=pointer:
                pointer=mydict[s[i]]+1
                mydict[s[i]]=i
                if maxlength<length:
                    maxlength=length
                length=i-pointer
            else:
                mydict[s[i]]=i
            length+=1
        if length>maxlength:
            return length
        return (maxlength)