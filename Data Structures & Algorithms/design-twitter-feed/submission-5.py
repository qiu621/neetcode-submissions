class Twitter:

    def __init__(self):
        self.user_to_tweets = defaultdict(list)
        self.user_to_follows = defaultdict(set)
        self.time_step = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user_to_tweets[userId].append((self.time_step, tweetId))
        self.time_step += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = self.user_to_tweets[userId][-10:]
        # print(len(heap))
        heapq.heapify(heap)
        for followee_id in self.user_to_follows[userId]:
            tweets = self.user_to_tweets[followee_id][-10:]
            for tweet in tweets:
                heapq.heappush(heap, tweet)
                if len(heap) > 10:
                    heapq.heappop(heap)


        res = []
        while heap:
            res.append(heapq.heappop(heap)[1])
        return res[::-1]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_to_follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.user_to_follows[followerId]:
            self.user_to_follows[followerId].remove(followeeId)
