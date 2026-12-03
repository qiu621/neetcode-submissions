# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if node is None:
                return 0, 0
            left_best, left_depth = dfs(node.left)
            right_best, right_depth = dfs(node.right)
            best = max(left_best, right_best, left_depth + right_depth)
            return best, max(left_depth, right_depth) + 1
        return dfs(root)[0]




        