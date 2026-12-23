# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        if head==None or head.next==None:
            return 
        list1=headlist=ListNode(head.val)
        curr=head.next
        while curr!=None:
            list1.next=ListNode(curr.val)
            list1=list1.next
            curr=curr.next
        prev=None
        curr=headlist
        newnode=curr.next
        while newnode!=None:
            curr.next=prev
            prev=curr
            curr=newnode
            newnode=newnode.next
        curr.next=prev
        list1=curr
        curr=head
        count=0
        while curr!=None:
            count+=1
            curr=curr.next
        Even=True
        if count==2:
            return
        if count%2==1:
            Even=False
        loop=count//2

        count=0
        curr=head
        while loop>count:
            
            temp=curr.next
            curr.next=ListNode(list1.val)
            curr.next.next=temp
            list1=list1.next
            curr=curr.next.next
        
            count+=1
            if Even==True and loop-1==count:
                break

        if Even==True and curr!=None:
            curr=curr.next
        if curr!=None:
            curr.next=None
        
