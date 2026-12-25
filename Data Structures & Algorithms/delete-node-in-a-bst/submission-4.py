# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        curr=root
        prev=None
        while True:
            if curr==None:
                return root
            if curr.val==key:
                if curr==root:
                    if root.right!=None:
                        root=curr.right
                        temp=root
                        while True:
                            if temp.left==None:
                                temp.left=curr.left
                                break
                            else:
                                temp=temp.left
                    else:
                        root=root.left

                elif curr.left==None and curr.right==None:
                    if prev.val<curr.val:
                        prev.right=None
                    else:
                        prev.left=None
                elif curr.left!=None  and curr.right==None:
                    if prev.val<curr.val:
                        prev.right=curr.left
                    else:
                        prev.left=curr.left
                elif curr.left==None  and curr.right!=None:
                    if prev.val>curr.val:
                        prev.left=curr.right
                        
                    else:
                        prev.right=curr.right
                else:
                    if prev.val>curr.val:
                        prev.left=curr.right
                        
                    else:
                        prev.right=curr.right
                    temp=curr.right
                    while True:
                        
                        if temp.left==None:
                            temp.left=curr.left
                            break
                        else:
                            temp=temp.left
                    
                break
            



            elif key<curr.val:
                prev=curr
                curr=curr.left
            elif key>curr.val:
                prev=curr
                curr=curr.right
            elif curr==None:
                return root
        return root

