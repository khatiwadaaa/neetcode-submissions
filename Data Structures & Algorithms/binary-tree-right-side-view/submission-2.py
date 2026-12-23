# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        queue=[]
        lists=[]
        if root is None:
            return []
        queue.append(root)
        lists.append(root.val)

        if queue[0].left is not None:
            queue.append(queue[0].left)
        if queue[0].right is not None:
            queue.append(queue[0].right)
        queue.pop(0)
        while queue:
            for i in range(0,len(queue)-1):
                if queue[0].left is not None:
                    queue.append(queue[0].left)
                if queue[0].right is not None:
                    queue.append(queue[0].right)
                queue.pop(0)
            if queue[0].left is not None:
                queue.append(queue[0].left)
            if queue[0].right is not None:
                queue.append(queue[0].right)
            lists.append(queue.pop(0).val)
        return lists