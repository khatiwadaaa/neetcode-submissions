class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=path.split("/")
        
        
        stack = [item for item in stack if item != ""]
        newstack=[""]
        for i in stack:
            if i=="..": 
                if len(newstack)!=1:
                    newstack.pop()
                    
                else:
                    continue
            elif i==".":
                continue
            else:
                newstack.append(i) 
        newstack="/".join(newstack)
        if len(newstack)==0:
            return "/"
        return newstack