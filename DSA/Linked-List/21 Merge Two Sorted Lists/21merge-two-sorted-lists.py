# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        l1=list1
        l2=list2
        dummy=ListNode(0)
        trvl=dummy
        while l1 and l2:
            if l2.val<=l1.val:
                trvl.next=l2
                l2=l2.next
                trvl=trvl.next
            else:
                trvl.next=l1
                l1=l1.next
                trvl=trvl.next
        while l1:
            trvl.next=l1
            l1=l1.next
            trvl=trvl.next
        while l2:
            trvl.next=l2
            l2=l2.next
            trvl=trvl.next
        
        return dummy.next