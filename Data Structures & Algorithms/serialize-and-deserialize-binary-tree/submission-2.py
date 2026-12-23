# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    def serialize(self, root: Optional[TreeNode]) -> str:
        queue=[]
        lists=[]
        if root is None:
            return ""
        lists.append(str(root.val))
        if root.left is not None:
            queue.append(root.left)
        else:
            queue.append(None)
        if root.right is not None:
            queue.append(root.right)
        else:
            queue.append(None)
        while queue:
            if queue[0]: 
                if queue[0].left is None:
                    queue.append(None)
                else:
                    queue.append(queue[0].left)
            if queue[0]:
                if queue[0].right is None:
                    queue.append(None)
                else:
                    queue.append(queue[0].right)
            if queue[0] is None:
                lists.append("null")
            else:
                lists.append(str(queue[0].val))
            queue.pop(0)
        for i in range(len(lists)-1,0,-1):
            if lists[i] !="null":
                break
            else:
                lists=lists[:i]
        return ",".join(lists)
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        queue=[]
        if len(data)==0:
            return None
        data = data.split(",")
     
        root=TreeNode(int(data[0]))
        queue.append(root)
        for i in range(1,len(data)):
            if data[i]!="null":
                queue.append(TreeNode(int(data[i])))
            else:
                queue.append(None)
        i=0
        j=1
        while i<len(queue):
            if queue[i]==None:
                i+=1
                continue
            if j>=len(queue):
                break
            if queue[j]==None:
                queue[i].left=None
            else:
                queue[i].left=queue[j]
            if j+1>=len(queue):
                break
            if queue[j+1]==None:
                queue[i].right=None
            else:
                queue[i].right=queue[j+1]
            i+=1
            j+=2
        return root
        
            
         
            
        
            