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

        list1=nexthead=Node(curr.val)
        while curr!=None:
            curr=curr.next
            if curr!=None:
                list1.next=Node(curr.val)
                list1=list1.next
        hold=head
        holdlist=nexthead
        random=head
        while hold!=None:
            curr=hold
            random=curr.random
            curr=head
            list1=nexthead
            while curr!=None and curr!=random:
                curr=curr.next
                list1=list1.next
            holdlist.random=list1
            hold=hold.next
            holdlist=holdlist.next
        return nexthead   