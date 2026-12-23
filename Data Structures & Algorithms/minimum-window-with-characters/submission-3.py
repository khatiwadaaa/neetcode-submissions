class Solution:
    def minWindow(self, s: str, t: str) -> str:
        mydict1={}
        mydict2={}
        l=0
        r=0
        found=False
        if len(s)<len(t):
            return ("")
        for i in t:
            mydict1[i]=mydict1.get(i,0)+1
        has=0
        word=""
        minlen=float("inf")
        while r<len(s):
            if s[r] in mydict1:
                mydict2[s[r]]=mydict2.get(s[r],0)+1
                if mydict2[s[r]] == mydict1[s[r]]:
                    has+=1
            while has==len(mydict1):
                if (r-l+1)<minlen:
                    minlen=(r-l+1)
                    word=s[l:r+1]
                if l<len(s) and s[l] in mydict2:
                    mydict2[s[l]]-=1
                    if mydict2[s[l]]<mydict1[s[l]]:
                        has-=1
                l+=1
            r+=1
        return word