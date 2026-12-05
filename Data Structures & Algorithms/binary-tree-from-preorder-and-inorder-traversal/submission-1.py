# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        value_to_inorder = {v : k for k, v in enumerate(inorder)}
        value_to_preorder = {v : k for k, v in enumerate(preorder)}

        def dfs(preorder_index, i, j):
            if i < 0 or j >= len(preorder) or i > j or preorder_index >= len(preorder):
                return None
                
            node = TreeNode(preorder[preorder_index])
            inorder_index = value_to_inorder[node.val]

            node.left = dfs(preorder_index+1, i, inorder_index-1)

            # right subtree starts at left size
            left_size = inorder_index - i + 1
            node.right = dfs(preorder_index+left_size, inorder_index+1, j)
            return node


        return dfs(0, 0, len(inorder)-1)
        