# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if root==None:
                return (0,0)
            
            left_rob,left_skip=dfs(root.left)
            right_rob, right_skip=dfs(root.right)
            current_rob=root.val+left_skip+right_skip
            current_skip=max(left_rob,left_skip)+max(right_rob, right_skip)
            
            return (current_rob,current_skip)
        return max(dfs(root))

        
        
        