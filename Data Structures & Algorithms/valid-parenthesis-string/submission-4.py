class Solution:
    def checkValidString(self, s: str) -> bool:
        stack=[]
        for i in range(len(s)):
            if s[i]=="(" or s[i]=="*":
                stack.append(s[i])
            if s[i]==")":
                astericcount=0
                if stack:
                    k=stack.pop()
                else:
                    return False
                while k!="(":
                    astericcount+=1
                    if stack:
                        k=stack.pop()
                    else:
                        break
                    
                if not stack and k!="(":
                    if astericcount>0:
                        astericcount-=1
                    else:
                        return False
                if astericcount>0:
                    for i in range(astericcount):
                        stack.append("*")
        if not stack:
            return True
        astericcount=0
        leftcount=0
        for j in range(len(stack)-1,-1,-1):
            if stack[j]=="(":
                leftcount+=1
            elif stack[j]=="*":
                astericcount+=1
            if leftcount>astericcount:
                return False
        
        if leftcount<=astericcount:
            return True
        elif astericcount>1 and leftcount==0:
            return True
        else:
            return False