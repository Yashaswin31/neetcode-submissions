# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return root
        if root.left is not None and root.right is not None:
            right = root.right
            left = root.left
            root.right = self.invertTree(left)
            root.left = self.invertTree(right)
            return root
        elif root.left is None and root.right is not None:
            root.left = self.invertTree(root.right)
            root.right = None
            return root
        elif root.right is None and root.left is not None:
            root.right = self.invertTree(root.left)
            root.left = None
            return root
        else:
            return root
        