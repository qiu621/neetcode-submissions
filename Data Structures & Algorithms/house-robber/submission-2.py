class Solution:
    def rob(self, nums: List[int]) -> int:
        # dp[i] = max can rob if you must rob nums[i]
        # dp[i] = max(dp[i-2] + nums[i])
        # dp[0] = nums[0]
        # dp[1] = nums[1]
        # if len(nums) == 1:
        #     return nums[0]
        # prev_prev, prev, curr = 0, nums[0], nums[1]
        # for i in range(2, len(nums)):
        #     prev_prev, prev, curr = prev, curr, max(prev + nums[i], prev_prev + nums[i])


        # return max(prev, curr)

        # dp[i] = best up to i
        prev, curr = 0, 0

        for i in range(len(nums)):
            prev, curr = curr, max(nums[i] + prev, curr)
        return curr
        