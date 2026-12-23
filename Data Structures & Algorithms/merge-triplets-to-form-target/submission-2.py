class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        mylist=[[],[],[]]
        for i in range(len(triplets)):
            if triplets[i][0]==target[0]:
                if triplets[i][1]>target[1] or triplets[i][2]>target[2]:
                    continue
                else:
                    mylist[0].append(i)
            if triplets[i][1]==target[1]:
                if triplets[i][0]>target[0] or triplets[i][2]>target[2]:
                    continue
                else:
                    mylist[1].append(i)
            if triplets[i][2]==target[2]:
                if triplets[i][0]>target[0] or triplets[i][1]>target[1]:
                    continue
                else:
                    mylist[2].append(i)
        if len(mylist[0])==0 or len(mylist[1])==0 or len(mylist[2])==0:
            return False
        return True
        
        
            