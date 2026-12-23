# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head==None:
            return head
        
        curr=head
        num=0
        while curr!=None:
            curr=curr.next
            num+=1
        if num==n:
            head=head.next
            return  head
        count=1
        n=num-n
        curr=head
        while count<n:
            curr=curr.next
            count+=1

        nextnode=curr.next
        curr.next=nextnode.next
        del (nextnode)
        return head
