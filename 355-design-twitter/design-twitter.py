import heapq

class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = {}
        self.following = {}

    def postTweet(self, userId, tweetId):
        if userId not in self.tweets:
            self.tweets[userId] = []

        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId):
        result = []
        users = self.following.get(userId, set()) | {userId}

        heap = []

        for user in users:
            if user in self.tweets and self.tweets[user]:
                time, tweetId = self.tweets[user][-1]
                index = len(self.tweets[user]) - 1

                heapq.heappush(
                    heap, (-time, tweetId, user, index)
                )

        while heap and len(result) < 10:
            time, tweetId, user, index = heapq.heappop(heap)
            result.append(tweetId)

            if index > 0:
                index -= 1
                next_time, next_tweet = self.tweets[user][index]

                heapq.heappush(
                    heap, (-next_time, next_tweet, user, index)
                )

        return result

    def follow(self, followerId, followeeId):
        if followerId not in self.following:
            self.following[followerId] = set()

        self.following[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        if followerId in self.following:
            self.following[followerId].discard(followeeId)