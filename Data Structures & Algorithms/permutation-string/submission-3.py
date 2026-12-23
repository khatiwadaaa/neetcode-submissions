class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l=0
        r=len(s1)-1
        mydict1={}
        mydict2={}
        if len(s2)<len(s1):
            return False
        for i in s1:
            mydict1[i]=mydict1.get(i,0)+1
        for i in range(0,len(s1)):
            mydict2[s2[i]]=mydict2.get(s2[i],0)+1

        while r<len(s2):
    
            if mydict1==mydict2:
                return (True)
            else:
                if mydict2[s2[l]]==1:
                    del mydict2[s2[l]]
                else:
                    mydict2[s2[l]]-=1
                l+=1
                r+=1
                if r<len(s2):
                    mydict2[s2[r]]=mydict2.get(s2[r],0)+1
        return (False)