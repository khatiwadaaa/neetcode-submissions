class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack=[]
        for i in operations:
            if i=="+":
                a=stack.pop()
                b=stack.pop()
                add=int(a)+int(b)
                stack.append(b)
                stack.append(a)
                stack.append(add)
            elif i=="D":
                a=stack.pop()
                double=2*int(a)
                stack.append(a)
                stack.append(double)
            elif i=="C":
                stack.pop()
            else:
                stack.append(int(i))
        total=0
        for j in stack:
            total+=int(j)
        return total