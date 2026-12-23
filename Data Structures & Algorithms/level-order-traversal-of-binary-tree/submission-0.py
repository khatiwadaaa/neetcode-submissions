# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.i=0
        self.count=0
        self.max=0
        self.lists=[]
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def count(root):
            if root is None:
                return
            self.count+=1
            if self.count>self.max:
                self.max=self.count
            count(root.left)
            count(root.right)
            self.count-=1
        def arr():
            for i in range(0,self.max):
                self.lists.append([])
        def level(root):
            if root is None:
                return 
            self.lists[self.i].append(root.val)
            self.i+=1
            level(root.left)
            level(root.right)
            self.i-=1
        count(root)
        arr()
        level(root)
        return self.lists