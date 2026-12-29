class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # dp[i][j] = common in first i, first j
        # dp[i][j] = dp[i-1][j-1] + 1 if text1[i] == text2[j]
        # catrabt crabt

        m, n = len(text1), len(text2)
        dp = [[0] * n for _ in range(m)]

        # dp[0][0] = text1[0] == text2[0]

        for i in range(m):
            for j in range(n):
                match = 1 if text1[i] == text2[j] else 0
                options = (match + (dp[i-1][j-1] if i > 0 and j > 0 else 0), 
                            dp[i-1][j] if i > 0 else 0,
                            dp[i][j-1] if j > 0 else 0)
                dp[i][j] = max(options)
        print(dp)
        return dp[-1][-1]


        