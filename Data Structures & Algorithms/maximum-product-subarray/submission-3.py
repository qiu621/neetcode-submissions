class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        #dp[i] is (largest_positive, largest_negative) up to i inclusive
        # dp[i] = (dp[i-1] positive/negative) * nums[i] depending on sign
        # last_negative, last_positive = 1, 1

        # best = -float('inf')
        # for num in nums:
        #     if num == 0:
        #         best = max(0, best)
        #         last_negative, last_positive = 1, 1
        #         continue
        #     elif num < 0:
        #         last_negative, last_positive = min(last_positive * num, num), max(last_negative * num, num)
        #     else:
        #         last_negative, last_positive = min(last_negative * num, num), max(last_positive * num, num)
        #     best = max(last_positive, best)
        # return best
        low = high = 1
        best = -float('inf')
        for num in nums:
            options = (low * num, high * num, num)
            low, high = min(options), max(options)
            best = max(best, high)
        return best