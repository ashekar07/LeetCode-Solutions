# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head:
            return True
        s=head
        f=head
        while f.next and f.next.next:
            s=s.next
            f=f.next.next
        sec=s.next
        prev=None
        
        while sec:
            nxt=sec.next
            sec.next=prev
            prev=sec
            sec=nxt
        first=head
        while prev:
            if first.val!=prev.val:
                return False
            first=first.next
            prev=prev.next
        return True

        
        