class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, path =[], []
        nums.sort()
        def dfs(target, start):
            if target == 0:
                res.append(path.copy())
                return
            for i in range(start, len(nums)):
                if nums[i] > target:
                    break
                path.append(nums[i])
                dfs(target-nums[i], i)
                path.pop()
        dfs(target, 0)
        return res

                


        