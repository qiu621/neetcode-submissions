class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        counts = {0 : 1}
        for num in nums:
            new_counts = defaultdict(int)
            for k, v in counts.items():
                new_counts[k + num] += v
                new_counts[k - num] += v
            counts = new_counts
        return counts[target]
        