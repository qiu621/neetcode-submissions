class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # dp[i][j] = common in first i, first j
        # dp[i][j] = dp[i-1][j-1] + 1 if text1[i] == text2[j]
        # catrabt crabt
        # this one was tough. i had the right recurrence but forgot the dp[i-1][j] and dp[i][j-1] cases
        # and also couldnt reconcile the "match" case which required dp[i-1][j-1] and the "continue" case
        # which carried over the max from the previous
        # even though i saw the sub-problem / dp aspect of if the first parts match, all we care about is 
        # the new character

        m, n = len(text1), len(text2)
        dp = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                match = 1 if text1[i] == text2[j] else 0
                options = (match + (dp[i-1][j-1] if i > 0 and j > 0 else 0), 
                            dp[i-1][j] if i > 0 else 0,
                            dp[i][j-1] if j > 0 else 0)
                dp[i][j] = max(options)
        return dp[-1][-1]


        