"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head==None:
            return head
        curr=head
        mydict={}
        while curr:
            mydict[curr]=Node(curr.val)
            curr=curr.next
        curr=head
        while curr:
            list1=mydict[curr]
            if curr.next!=None:
                list1.next=mydict[curr.next]
            if curr.random!=None:
                list1.random=mydict[curr.random]
            curr=curr.next
            list1=list1.next
        return mydict[head]  