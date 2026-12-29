from functools import cache
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        @cache
        def best(i, holding):
            if i < 0:
                return 0
            elif i == 0:
                return -prices[0] if holding else 0 
            elif not holding:
                return max(best(i-1, False), best(i-1, True) + prices[i])
            else:
                return max(best(i-1, True), best(i-2, False) - prices[i])
        return best(len(prices)-1, False)
        