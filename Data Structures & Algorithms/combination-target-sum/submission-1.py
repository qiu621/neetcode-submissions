class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort(reverse=True)
        def dfs(subset, target, start):
            if target == 0:
                res.append(subset[::])
            else:
                for i in range(start, len(nums)):
                    num = nums[i]
                    if num <= target:
                        subset.append(num)
                        dfs(subset, target-num, i)
                        subset.pop()
        dfs([], target, 0)
        return res

                


        