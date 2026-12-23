# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.lists=[]
        self.Nope=True
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def fill(root):
            if root is None:
                return
            fill(root.left)
            self.lists.append(root.val)
            fill(root.right)
        fill(root)
        for i in range(1,len(self.lists)):
            if self.lists[i-1]<self.lists[i]:
                pass
            else:
                self.Nope=False
                break
        return self.Nope
        