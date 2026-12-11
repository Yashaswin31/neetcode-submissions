# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def inorder(self, x):
        def traversal(x):
            if x is None:
                return []
            a = self.inorder(x.left)
            b = [x.val]
            c = self.inorder(x.right)
            return a + b + c
        return traversal(x)


    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        lst = self.inorder(root)
        return lst[k-1]