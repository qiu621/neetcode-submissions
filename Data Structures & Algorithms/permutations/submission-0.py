class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, path = [], []
        nums = deque(nums)
        def dfs():
            if len(nums) == 0:
                res.append(path.copy())
                return
            for i in range(len(nums)):
                path.append(nums.popleft())
                dfs()
                nums.append(path.pop())

        dfs()
        return res
        