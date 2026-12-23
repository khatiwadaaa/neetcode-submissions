class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mydict={"2":"abc","3":"def", "4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        res=[]
        word=[]
        if len(digits)==0:
            return []
        def dfs(i):
            if i>=len(digits):
                res.append("".join(word))
                return
            for j in range(0,len(mydict[digits[i]])):
                word.append(mydict[digits[i]][j])
                dfs(i+1)
                word.pop()
        dfs(0)
        return res
                