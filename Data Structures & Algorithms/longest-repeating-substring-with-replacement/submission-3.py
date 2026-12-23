class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mydict={}
        length=0
        maxfreq=0
        l=0
        r=0
        for r,i in enumerate(s):
            mydict[i]=mydict.get(i,0)+1
            maxfreq=max(maxfreq,mydict[i])  
            if (r-l+1)-maxfreq<=k:
                if length<(r-l+1):
                    length=(r-l+1)
            else:
                mydict[s[l]]-=1
                l=l+1
     
        return (length)