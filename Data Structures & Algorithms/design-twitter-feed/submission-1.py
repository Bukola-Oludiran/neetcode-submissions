class Twitter:

    def __init__(self):
        self.network = {}
        self.posts = []
        self.time = 0

        

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId in self.network:
            if userId not in self.network[userId]:
                self.network[userId].add(userId)
        else:
            self.network[userId] = set([userId])


        timeStamp = self.time
        heapq.heappush(self.posts, (-timeStamp ,tweetId, userId))
        self.time += 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        count = 10
        copy = self.posts.copy()
        while copy and count > 0:
            timeStamp,tID, userID = heapq.heappop(copy)
            if userID in self.network[userId]:
                feed.append(tID)
                count -= 1
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.network:
            self.network[followerId].add(followeeId)
        else:
            self.network[followerId] = set([followeeId])
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.network[followerId]:
            self.network[followerId].remove(followeeId)


        
