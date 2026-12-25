class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # dp[i] is min cost to arrive at ith staircase
        # dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])
        # dp[0] = 0
        # dp[1] = 0

        prev = 0
        curr = 0

        for i in range(2, len(cost)+1):
            curr, prev = min(prev + cost[i-2], curr+cost[i-1]), curr

        return curr