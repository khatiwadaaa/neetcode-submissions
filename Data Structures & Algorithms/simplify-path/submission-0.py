class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=path.split("/")
        
        for i in stack:
            temp=i
            for j in range(len(i)):
                if i[j]=="/":
                    temp=temp[1:]
                else:
                    break
        stack = [item for item in stack if item != ""]
        newstack=["/"]
        for i in stack:
            if i=="..": 
                if len(newstack)!=1:
                    newstack.pop()
                    newstack.pop()
                else:
                    continue
            elif i==".":
                continue
            else:
                newstack.append(i) 

                newstack.append("/")
        newstack="".join(newstack)
        if len(newstack)!=1:
            newstack=newstack[:len(newstack)-1]
        return newstack