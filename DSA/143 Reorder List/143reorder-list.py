# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
""" 
        s=head
        f=head
        while f.next and f.next.next:
            s=s.next
            f=f.next.next
        second=s.next
        s.next=None       
        prev=None
        while second:
            nxt=second.next
            second.next=prev
            prev=second
            second=nxt
        first=head
        second=prev
        while second:
            n1=first.next
            n2=second.next
            first.next=second
            second.next=n1
            first=n1
            second=n2
            

    
                