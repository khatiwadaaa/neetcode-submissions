# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def traverseright(root):
            root=root.right
            return root
        def traverseleft(root):
            root=root.left
            return root
        if root==None:
            root=TreeNode(val)
            return root
        curr=root
        while True:
            if curr.val>=val and curr.left!=None:
                curr=traverseleft(curr)
            elif curr.val>=val and curr.left==None:
                curr.left=TreeNode(val)
                break
            elif curr.val<val and curr.right!=None:
                curr=traverseright(curr)
            elif curr.val<val and curr.right==None:
                curr.right=TreeNode(val)
                break
        return root
        
            
