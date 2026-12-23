# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if lists==[]:
            return None
        head=ListNode(float("-inf"))
        head.next=lists[0]
        for i in range(1,len(lists)):
            temp=head.next
            curr=lists[i]
            new=curr
            if curr.val<temp.val:
                head.next=curr
                new=new.next
                curr.next=temp
                prev=curr
                curr=new
            else:
                prev=temp
                temp=temp.next
                
            while curr!=None:
                if temp==None:
                    prev.next=curr
                    break
                if curr.val<=temp.val:
                    prev.next=curr
                    new=new.next
                    curr.next=temp
                    prev=curr
                    curr=new
                else:
                    prev=temp
                    temp=temp.next
                
        return head.next
                    