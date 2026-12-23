# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
            self.i=0
            self.list=[]
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        newlist=[]
        def level(root):
            if root is None:
                return
            if self.i==len(self.list):
                self.list.append([])
            self.list[self.i].append(root.val)
            self.i+=1
            level(root.left)
            level(root.right)
            self.i-=1
        level(root)
        for i in self.list:
            newlist.append(i[-1])
        return newlist