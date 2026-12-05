# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = -float('inf')
        def dfs(node):
            nonlocal best
            if node is None:
                return 0

            left_best = max(dfs(node.left), 0)
            right_best = max(dfs(node.right), 0)

            best = max(left_best + right_best + node.val, best)
            return max(left_best + node.val, right_best + node.val)
        dfs(root)
        return best
        