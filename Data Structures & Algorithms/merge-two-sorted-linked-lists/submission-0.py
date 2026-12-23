# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        
        curr1=list1
        curr2=list2
        if (curr1==None and curr2==None):
            return None
        if curr1==None:
            return curr2
        if curr2==None:
            return curr1
        if curr1.val >curr2.val:
            list3=ListNode(curr2.val)
            curr2=curr2.next
        else:
            list3=ListNode(curr1.val)
            curr1=curr1.next
        curr=list3
        while curr1!=None and curr2!=None:
            if curr1.val >curr2.val:
                curr.next=ListNode(curr2.val)
                curr2=curr2.next
            else:
                curr.next=ListNode(curr1.val)
                curr1=curr1.next
            curr=curr.next
        if curr1==None and curr2==None:
            return list3
        elif curr1==None:
            while curr2!=None:
                curr.next=ListNode(curr2.val)
                curr2=curr2.next
                curr=curr.next  
        else:
            while curr1!=None:
                curr.next=ListNode(curr1.val)
                curr1=curr1.next
                curr=curr.next
        return list3