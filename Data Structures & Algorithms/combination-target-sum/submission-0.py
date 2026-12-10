class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort(reverse=True)
        def dfs(subset, target, nums):
            if target == 0:
                res.append(subset[::])
            else:
                for i, num in enumerate(nums):
                    if num <= target:
                        subset.append(num)
                        dfs(subset, target-num, nums[i:])
                        subset.pop()
        dfs([], target, nums)
        return res

                


        