# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if node is None:
                return True, 0
            left_balanced, left_depth = dfs(node.left)
            right_balanced, right_depth = dfs(node.right)
            node_balanced = abs(right_depth-left_depth) <= 1
            return left_balanced and right_balanced and node_balanced, max(left_depth, right_depth) + 1
        return dfs(root)[0]
        