class FreqStack:

    def __init__(self):
        self.stack=[]
        self.mydict={}
        self.maxi={}
        self.maximum=float("-inf")

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val in self.mydict:
            self.mydict[val]+=1
        else:
            self.mydict[val]=1
        if self.maximum<self.mydict[val]:
            self.maxi={val:self.mydict[val]}
            self.maximum=self.mydict[val]
        elif self.maximum==self.mydict[val]:
            self.maxi[val]=self.mydict[val]

    def pop(self) -> int:
        otherstack=[]
        
        while True:
            if self.stack:
                s=self.stack.pop()
            else:
                break 
            if s in self.maxi:
                break
            else:
                otherstack.append(s)
        self.mydict[s]-=1

        if len(self.maxi)==1:
            self.maximum=float("-inf")

            for i in self.mydict:
                if self.mydict[i]>self.maximum:
                    self.maxi={i:self.mydict[i]}
                    self.maximum=self.mydict[i]
                elif self.mydict[i]==self.maximum:
                    self.maxi[i]=self.mydict[i]
        else:
            del self.maxi[s]
        
        if self.mydict[s]==0:
            del self.mydict[s]
        while otherstack:
            j=otherstack.pop()
            self.stack.append(j)
        return s
        
        

        
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()