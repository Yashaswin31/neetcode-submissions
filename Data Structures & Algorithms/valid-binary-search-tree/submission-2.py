# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True
        if self.isValidBST(root.left) and self.isValidBST(root.right):
            if root.left is None and root.right is None:
                return True
            elif root.left is not None and root.right is None:
                x = root.left
                while x.right is not None:
                    x = x.right
                if root.val > x.val:
                    return True
            elif root.left is None and root.right is not None:
                x = root.right
                while x.left is not None:
                    x = x.left
                if root.val < x.val:
                    return True
            else:
                x = root.left 
                y = root.right
                while x.right is not None:
                    x = x.right
                while y.left is not None:
                    y = y.left
                if root.val > x.val and root.val < y.val:
                    return True
        return False