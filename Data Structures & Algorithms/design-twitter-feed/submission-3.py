class Twitter:

    def __init__(self):
        self.following={}
        self.posts={}
        self.timestamp=0
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp+=1
        if userId in self.posts:
            self.posts[userId].append([self.timestamp,tweetId])
        else:
            self.posts[userId]=[[self.timestamp,tweetId]]

    def getNewsFeed(self, userId: int) -> List[int]:
        res=[]
        total=[]
        if userId in self.following:
            total=[]
            for i in self.following[userId]:
                if i!=userId:
                    total.extend(self.posts[i])
        if userId in self.posts:
            total.extend(self.posts[userId])
        total=[[-t,tid] for t,tid in total]
        heapq.heapify(total)
        j=10
        while total and j>0:
            x=heapq.heappop(total)
            res.append(x[1])
            j-=1
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            if followeeId not in self.following[followerId]:
                self.following[followerId].append(followeeId)
        else:
            self.following[followerId]=[followeeId]

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            for i in self.following[followerId]:
                if i==followeeId:
                    self.following[followerId].remove(followeeId)
                    break
