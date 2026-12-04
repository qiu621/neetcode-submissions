# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def check_tree(a, b):
            if not a or not b:
                return a is b
            return a.val == b.val and check_tree(a.left, b.left) and check_tree(a.right, b.right)

        if not root or not subRoot:
            return root is subRoot
        
        return (
            check_tree(root, subRoot)
            or self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot))
        
        