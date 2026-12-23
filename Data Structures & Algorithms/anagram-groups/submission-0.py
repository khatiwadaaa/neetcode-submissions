class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mydict={}
        output=[]
        for i in strs:
            key=','.join(sorted(i))
            if key in mydict:
                mydict[key].append(i)
            else:
                mydict[key]=[i]
        for j in mydict:
            output.append(mydict[j])
        return output