class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        for i in s:
            if i=="]":
                s=stack.pop()
                temp=""
                while s!="[":
                    temp=s+temp
                    s=stack.pop()
                s=stack.pop()
                num=""
                while s.isdigit()!=False:
                    num=s+num
                    if stack:
                        s=stack.pop()
                    else:
                        break
                if s.isdigit()==False:
                    stack.append(s)

                temp=int(num)*temp
                stack.append(temp)
                
            else:
                stack.append(i)
        return "".join(stack)
                
                 