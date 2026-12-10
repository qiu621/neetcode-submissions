class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        for num in nums:
            level = []
            for existing in res:
                level.append(existing.copy() + [num])
            res.extend(level)
        return res

        