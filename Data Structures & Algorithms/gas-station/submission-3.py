class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        difference=[]
        Tgas=0
        Tcost=0
        for i in range(len(gas)):
            difference.append(gas[i]-cost[i])
            Tgas+=gas[i]
            Tcost+=cost[i]
        if Tcost>Tgas:
            return -1
        for i in range(len(gas)):
            total=difference[i]
            j=i
            while total>=0:
               j+=1 
               if j==len(gas):
                   return i
               total+=difference[j]
        return -1

        