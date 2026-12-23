class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        mydict={}
        output=[]
        visit=set()
        l,r=0,0
        for i in range(len(s)):
            mydict[s[i]]=mydict.get(s[i],0)+1
        while r<len(s):
            if not visit and r!=0:
                output.append(r-l)
                l=r
                
            mydict[s[r]]-=1
            if s[r] not in visit:
                visit.add(s[r])
            if mydict[s[r]]==0:
                del mydict[s[r]]
                visit.remove(s[r])
            r+=1
        output.append(r-l)
        return output
            