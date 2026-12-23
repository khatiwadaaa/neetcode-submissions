# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.count=1
        self.result=None
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def inorder(root,k):
            if root is None or self.result is not None:
                return 
            inorder(root.left,k)
            if self.count==k:
                self.result=root.val
            self.count+=1
            inorder(root.right,k)
        inorder(root,k)
        return self.result
                
        
        
        