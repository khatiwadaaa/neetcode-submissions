# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.found=True
        def Node(q,p):
            if q is None and p is None:
                return 0
            if q is None or p is None:
                self.found=False
            else:
                if q.val==p.val:
                    pass
                else:
                    self.found=False
                Node(q.left,p.left)
                Node(q.right,p.right)
        Node(q,p)
        return self.found
            