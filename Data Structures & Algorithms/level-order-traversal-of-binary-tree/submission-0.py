# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        queue = []
        queue.append([root, 1])
        ans = [[]]
        while len(queue) > 0:
            x = queue.pop(0)
            level = x[1]
            node = x[0]
            if len(ans) < level:
                ans.append([])
            ans[level - 1].append(node.val)
            if node.left is not None:
                queue.append([node.left, level + 1])
            if node.right is not None:
                queue.append([node.right, level + 1])
        return ans
        
