# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def inorder(self, x):
        def traversal(root, inorder = []):
            if root is None:
                return []
            a = traversal(root.left)
            b = [root.val]
            c = traversal(root.right)
            return a + b + c
        return traversal(x)

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        lst = self.inorder(root)
        return lst[k-1]