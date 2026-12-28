import bisect
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # dp[i] = longest sequence up to i
        # dp[i] = max(dp[j] + 1 for j in range(i) if nums[j] > nums[i])

        # dp = [1] * len(nums)
        # for i in range(1, len(nums)):
        #     for j in range(i):
        #         if nums[i] > nums[j]:
        #             dp[i] = max(dp[i], dp[j] + 1)
        # return max(dp)
        dp = []
        best = 0
        for num in nums:
            if not dp or num > dp[-1]:
                dp.append(num)
                best = max(best, len(dp))
                continue
            idx = bisect.bisect_left(dp, num)
            dp[idx] = num
        return best


        
        