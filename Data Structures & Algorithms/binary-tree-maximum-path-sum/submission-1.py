# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.sum=float("-inf")
        def traversal(root):
            if root is None:
                return 0
            left=traversal(root.left)
            right=traversal(root.right)
            self.sum = max(self.sum, max(0, left) + max(0, right) + root.val)
            return max(0,max(left,right))+root.val
        traversal(root)
        return self.sum