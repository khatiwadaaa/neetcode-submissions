class TimeMap:

    def __init__(self):
        self.mydict={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.mydict:
            self.mydict[key].append([value,timestamp])
        else:
            self.mydict[key]=[[value,timestamp]]

    def get(self, key: str, timestamp: int) -> str:
        if key in self.mydict:
            top=0
            bottom=len(self.mydict[key])-1
            result=-1
            while top<=bottom:
                mid=(top+bottom)//2
                if timestamp==self.mydict[key][mid][1]:
                    return self.mydict[key][mid][0]
                elif self.mydict[key][mid][1]>timestamp:
                    bottom=mid-1
                else:
                    result=mid
                    top=mid+1
            if result!=-1:
                return self.mydict[key][result][0]
                
        return ""