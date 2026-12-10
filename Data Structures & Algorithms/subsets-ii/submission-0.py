class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = [[]]
        def dfs(i):
            if i >= len(nums):
                return
            res.extend([p + [nums[i]] for p in res])
            dfs(i+1)

        dfs(0)
        return [list(t) for t in set(tuple(r) for r in res)]
        