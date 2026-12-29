class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[i][j] ways to make i using the first j coins
        # dp[i][j-1] + dp[i-coins[j]][j]



        dp = [[0] * len(coins) for _ in range(amount+1)]
        dp[0][0] = 1


        for i in range(amount+1):
            for j in range(len(coins)):
                if i >= coins[j]:
                    dp[i][j] += dp[i-coins[j]][j]
                if j >= 1:
                    dp[i][j] += dp[i][j-1]
        return dp[-1][-1]
        