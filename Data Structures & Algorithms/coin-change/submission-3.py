class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
            
        dp = [-1] * (amount + 1)

        for coin in coins:
            if coin <= amount:
                dp[coin] = 1

        for i in range(min(coins), amount+1):
            if dp[i] == -1:
                continue 

            for coin in coins:
                if coin + i > amount:
                    continue

                if dp[coin+i] == -1:
                    dp[coin+i] = dp[i] + 1
                else:
                    dp[coin+i] = min(dp[i] + 1, dp[coin+i])
        return dp[-1]

        