# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = root.val
        def dfs(node):
            nonlocal best
            if node is None:
                return 0

            left_best = dfs(node.left)
            right_best = dfs(node.right)

            best = max(left_best + right_best + node.val, best)
            return max(left_best + node.val, right_best + node.val, node.val, 0)
        dfs(root)
        return best
        