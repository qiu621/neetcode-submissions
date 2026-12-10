class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res, path = [], []
        def dfs(target, i):
            if target == 0:
                res.append(path.copy())
                return
            for j in range(i, len(candidates)):
                if candidates[j] > target:
                    break
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                path.append(candidates[j])
                dfs(target-candidates[j], j+1)
                path.pop()

        dfs(target, 0)
        return res
        