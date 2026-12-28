class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        exists = set()
        for num in nums:
            exists.update([num+num2 for num2 in exists])
            exists.add(num)
        total = sum(nums)
        return sum(nums) // 2 in exists if total % 2 == 0 else False 
        