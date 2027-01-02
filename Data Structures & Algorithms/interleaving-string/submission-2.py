class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # dp[i][j] whether first i, j 1 indexed inclusive are interleavable

        m, n = len(s1), len(s2)
        dp = [[False] * (n+1) for _ in range(m+1)]

        for i in range(m+1):
            dp[i][0] = s3[:i] == s1[:i]

        for j in range(n+1):
            dp[0][j] = s3[:j] ==  s2[:j]

        if m + n != len(s3):
            return False

        for i in range(1, m+1):
            for j in range(1, n+1):
                k = i + j
                char = s3[i+j-1]
                dp[i][j] = (dp[i-1][j] and s1[i-1] == char)  or (dp[i][j-1] and s2[j-1] == char)

        return dp[-1][-1] 