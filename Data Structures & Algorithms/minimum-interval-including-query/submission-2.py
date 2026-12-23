class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        mydict={}
        output=[]
        mini=float("inf")
        maxi=float("-inf")
        for i in intervals:
            if i[0]<mini:
                mini=i[0]
            if maxi<i[1]:
                maxi=i[1]
        for i in range(mini,maxi+1):

            mydict[i]=float("inf")
        for i in intervals:
            for j in range(i[0],i[1]+1):
                mydict[j]=min(mydict[j],(i[1]-i[0]+1))
        for j in queries:
            if j not in mydict or mydict[j]==float("inf"):
                output.append(-1)
            else:
                output.append(mydict[j])
        return output