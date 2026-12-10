class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # res, path = [], []
        # nums = deque(nums)
        # def dfs():
        #     if len(nums) == 0:
        #         res.append(path.copy())
        #         return
        #     for i in range(len(nums)):
        #         path.append(nums.popleft())
        #         dfs()
        #         nums.append(path.pop())

        # dfs()
        # return res
        res, path, used = [], [], [False] * len(nums)
        def dfs():
            if len(path) == len(nums):
                res.append(path.copy())
                return
            for i in range(len(nums)):
                if used[i]:
                    continue
                path.append(nums[i])
                used[i] = True
                dfs()
                path.pop()
                used[i] = False

        dfs()
        return res
        