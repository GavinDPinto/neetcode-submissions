class User:
    def __init__(self, userId):
        self.userId = userId
        self.followers = set()
        self.followees = set()

class Twitter:

    def __init__(self):
        self.users = {}
        self.tweets = []

    def _getUser(self, userId):
        userObj = None
        if userId not in self.users:
            userObj = User(userId)
            self.users[userId] = userObj
        else:
            userObj = self.users[userId]
        return userObj

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.append([tweetId, userId])

    def getNewsFeed(self, userId: int) -> List[int]:
        userObj = self._getUser(userId)
        i = len(self.tweets) - 1
        ret = []
        while len(ret) < 10 and i >= 0:
            curTweet = self.tweets[i][0]
            tweeterId = self.tweets[i][1]
            if (tweeterId in userObj.followees or tweeterId == userId):
                ret.append(curTweet)
            i -= 1
        return ret  
        

    def follow(self, followerId: int, followeeId: int) -> None:
        followerObj = self._getUser(followerId)
        followeeObj = self._getUser(followeeId)
        followerObj.followees.add(followeeId)
        followeeObj.followers.add(followerId)

        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        followerObj = self._getUser(followerId)
        followeeObj = self._getUser(followeeId)
        followerObj.followees.discard(followeeId)
        followeeObj.followers.discard(followerId)

        
