# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.found=True 
        def node(root):
               
            if root is None:
                return 0
            left=node(root.left)
            right=node(root.right)
            if left==right or left+1==right or left-1==right:
                pass
            else:
                self.found=False
            return 1+max(left,right)
        node(root)
        return self.found