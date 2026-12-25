class Solution:
    def rob(self, nums: List[int]) -> int:
        def _rob(i, j):
            prev = curr = 0
            for k in range(i, j):
                prev, curr = curr, max(prev + nums[k], curr)
            return curr


        return max(nums[0], _rob(0, len(nums)-1), _rob(1, len(nums)))
        