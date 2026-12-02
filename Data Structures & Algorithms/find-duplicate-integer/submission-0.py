class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        fast = slow = nums[0]
        seen = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                start = nums[0]
                while start != slow:
                    start = nums[start]
                    slow = nums[slow]
                    
                return start