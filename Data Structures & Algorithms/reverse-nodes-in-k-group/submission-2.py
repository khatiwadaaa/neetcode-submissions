# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head==None or head.next==None:
            return head
        temp=head
        count=0
        while temp!=None:
            temp=temp.next
            count+=1
        num=1
        prev=head
        curr=head.next
        while num<k:
            new=curr.next
            curr.next=prev
            prev=curr
            curr=new
            num+=1
        newhead=prev
        prev=curr
        if curr!=None:
            curr=curr.next
        else:
            head.next=None
            
        for i in range(k,count,k):
            if count-i>=k:
                start=prev
                num=1
                while num<k:
                    new=curr.next
                    curr.next=prev
                    prev=curr
                    curr=new
                    num+=1
                head.next=prev
                head=start
                prev=curr
                if curr!=None:
                    curr=curr.next
                head.next=None
            else:
                head.next=prev
            
        return newhead
            
       