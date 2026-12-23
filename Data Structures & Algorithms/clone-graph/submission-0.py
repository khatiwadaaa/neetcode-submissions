"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        mydict={}
        mydict[node.val]=head=Node(node.val)
        def dfs(head,node):
            i=0
            if i==len(node.neighbors):
                return
            for i in range(0,len(node.neighbors)):
                if node.neighbors[i].val not in mydict:
                    mydict[node.neighbors[i].val]=Node(node.neighbors[i].val)
                    head.neighbors.append(mydict[node.neighbors[i].val])
                    dfs(head.neighbors[i],node.neighbors[i])
                else:
                    head.neighbors.append(mydict[node.neighbors[i].val])
                    
            
        dfs(head,node)    
        return head