class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp[i] if up to i, exclusive, can be segmented
        # dp[j] = any(dp[i] + s[i:j] in wordDict for i in range(0, len(j)) )
        dp = [False] * (len(s)+1)
        wordDict = set(wordDict)
        dp[0] = True
        for j in range(1, len(s)+1):
            dp[j] = any(dp[i] and (s[i:j] in wordDict) for i in range(j))

        return dp[-1]
        