class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums)
        while low < high:
            # Go left if 
            # A: sorted and nums[low] <= target <= nums[mid]
            # B: not sorted nums[mid] <= nums[low], like 6 7 1 2 3 
            # and target >= nums[low] OR target <= nums[mid]
            mid = (low + high) // 2
            if (nums[low] <= target <= nums[mid]) or (nums[low] > nums[mid] and (nums[mid] >= target or target >= nums[low])):
                high = mid
            else:
                low = mid + 1
        return low if low < len(nums) and nums[low] == target else -1