class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        difference=[]
        index=[]
        Tcost=0
        Tgas=0
        for i in range(len(gas)):
            difference.append(gas[i]-cost[i])
            if gas[i]-cost[i]>=0:
                index.append(i)
            Tgas+=gas[i]
            Tcost+=cost[i]
        if Tcost>Tgas:
            return -1
        j=index[0]
        for i in index:
            if i!=index[0] and j>=i :
                continue
            total=difference[i]
            j=i
            while total>=0:
               j+=1 
               if j==len(gas):
                   return i
               total+=difference[j]
        return -1

        