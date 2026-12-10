class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res, path = [[]], []
        def dfs(i):
            for j in range(i, len(nums)):
                if j > i and nums[j] == nums[j-1]:
                    continue
                path.append(nums[j])
                res.append(path.copy())
                dfs(j+1)
                path.pop()
            

        dfs(0)
        return res
        