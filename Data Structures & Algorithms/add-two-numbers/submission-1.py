# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr=l1
        int1=""
        while curr!=None:
            int1=str(curr.val)+int1
            curr=curr.next
        curr=l2
        int2=""
        while curr!=None:
            int2=str(curr.val)+int2
            curr=curr.next
        sum=int(int1)+int(int2)
        sum=str(sum)[::-1]
        l3=head=ListNode(int(sum[0]))
        for i in range(1,len(sum)):
            l3.next=ListNode(int(sum[i]))
            l3=l3.next
        return head
    