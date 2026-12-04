# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        # def dfs(node, i):
        #     if node is None:
        #         return None, i
        #     left, i = dfs(node.left, i)
        #     if left is not None:
        #         return left, k

        #     if i + 1 == k:
        #         return node.val, k 

        #     right, i = dfs(node.right, i + 1)
        #     if right is not None:
        #         return right, k

        #     return None, i
        # return dfs(root, 0)[0]
        stack, node = [], root
        while True:
            while node:
                stack.append(node)
                node = node.left
            
            node = stack.pop()
            k -= 1
            if k == 0:
                return node.val

            node = node.right
