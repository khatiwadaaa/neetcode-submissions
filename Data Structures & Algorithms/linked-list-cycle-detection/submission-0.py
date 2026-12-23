# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head==None or head.next==None:
            return False
        one=head
        two=head
        one=one.next
        if two.next!=None:
            two=two.next.next
        while one!=None and two!=None:
            if one==two:
                return True
            one=one.next
            if two.next!=None:
                two=two.next.next
            else:
                return False
        return False