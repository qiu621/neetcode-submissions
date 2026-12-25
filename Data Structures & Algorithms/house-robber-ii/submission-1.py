class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        # same as house_robber 1, except you can only rob first or last. 
        def _rob(i, j):
            prev = curr = 0
            for k in range(i, j):
                prev, curr = curr, max(prev + nums[k], curr)
            return max(prev, curr)


        return max(_rob(0, len(nums)-1), _rob(1, len(nums)))
        