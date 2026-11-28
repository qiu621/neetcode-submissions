class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums)
        while low < high:
            mid = (low + high) // 2
            if (nums[low] <= nums[mid] and nums[low] <= target <= nums[mid]) or (nums[low] > nums[mid] and (target >= nums[low] or target <= nums[mid])):
                high = mid
            else:
                low = mid + 1
        return low if (low < len(nums) and nums[low] == target) else -1
        