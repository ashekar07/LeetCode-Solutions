# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr=head
        prev=None
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        return prev
        # stk=[]
        # temp=head
        # while temp is not None:
        #     stk.append(temp.val)
        #     temp=temp.next
        # temp=head
        # while temp is not None:
        #     ele=stk.pop()
        #     temp.val=ele
        #     temp=temp.next
        # return head