class Solution:
    def findMin(self, nums: List[int]) -> int:
        # find first num >= nums[-1]
        target = nums[-1]
        low, high = 0, len(nums)
        while low < high:
            mid = (low + high) // 2
            if nums[mid] <= target:
                high = mid
            else:
                low = mid + 1
        # At the end, low is the first index that is less than or equal to target, so minus one
        return nums[low]
        