class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if float(len(hand)//groupSize) != len(hand)/groupSize:
            return False
        visit=[]
        for i in range(len(hand)):
            visit.append(i)
        hand.sort()
        temp=[]
        prev=0
        i=1
        temp.append(visit[prev])
        while visit:
            count=1
            while count<groupSize:
                if hand[visit[i]]==hand[visit[prev]]:
                    i+=1
                    if i>len(visit)-1:
                        return False
                    

                elif hand[visit[i]]==hand[visit[prev]]+1:
                    prev=i
                    i+=1
                    temp.append(visit[prev])
                    count+=1
                    if visit and i>len(hand)-1 and count<groupSize:
                        return False
                    
                else:
                    return False
            for j in temp:
                visit.remove(j)
            temp=[]
            prev=0
            i=1
            
            if visit:
                temp.append(visit[prev])
        if visit:
            return False
        return True
            