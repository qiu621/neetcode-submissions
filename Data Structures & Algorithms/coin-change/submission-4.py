class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # if amount == 0:
        #     return 0
            
        # dp = [-1] * (amount + 1)

        # for coin in coins:
        #     if coin <= amount:
        #         dp[coin] = 1

        # for i in range(min(coins), amount+1):
        #     if dp[i] == -1:
        #         continue 

        #     for coin in coins:
        #         if coin + i > amount:
        #             continue

        #         if dp[coin+i] == -1:
        #             dp[coin+i] = dp[i] + 1
        #         else:
        #             dp[coin+i] = min(dp[i] + 1, dp[coin+i])
        # return dp[-1]
        # dp[i] = min coins to make i
        # dp[i] = min(dp[i-coin] for coin in coins)

        dp = [0] + [float('inf')] * amount
        for i in range(1, amount+1):
            for coin in coins:
                if i - coin >= 0:
                    dp[i] = min(dp[i], dp[i-coin] + 1)
        return -1 if dp[-1] == float('inf') else dp[-1]


        