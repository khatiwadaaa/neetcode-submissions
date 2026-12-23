class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        i=0
        output=[]
        while i<len(arr) and arr[i]<x:
            i+=1
        if i==len(arr):
            return arr[len(arr)-k:]
        r=i
        l=r-1
        if r==0:
            return arr[:k]
        while len(output)<k:
            if r<len(arr) and abs(x-arr[l])>abs(x-arr[r]):
                output.append(arr[r])
                r+=1
            else:
                if l>=0:
                    output.append(arr[l])
                    l-=1
                else:
                    while r<len(arr) and len(output)<k:
                        output.append(arr[r])
                        r+=1
        output.sort()
        return output
