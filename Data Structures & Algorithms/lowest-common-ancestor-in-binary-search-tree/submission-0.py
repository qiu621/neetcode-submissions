# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(node, p, q):
            if node is None:
                return None
            if node is p or node is q:
                return node
            left = dfs(node.left,p,q)
            right = dfs(node.right,p,q)
            if left and right:
                return node
            else:
                return left or right
        return dfs(root, p, q)
            
        