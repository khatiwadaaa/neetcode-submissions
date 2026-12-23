# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        current=head
        count=1
        leftnode=head
        rightnode=head
        prev=head
        if left==right:
            return head
        while right!=count and current.next!=None:
            if left==count:
                leftnode=current
            elif left!=1 and left-1==count:
                prev=current
            count+=1
            current=current.next
        
        rightnode=current
        
        nextnode=leftnode.next
        leftnode.next=rightnode.next
        if left!=1:
            prev.next=rightnode
        else:
            head=rightnode
        count=right-left
        prevnode=leftnode
        while count!=0:
            leftnode=nextnode
            nextnode=leftnode.next
            leftnode.next=prevnode
            count-=1
            prevnode=leftnode
            

        
        return head        



        