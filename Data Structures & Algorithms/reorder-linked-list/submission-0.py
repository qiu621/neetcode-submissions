# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find middle
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        def reverse(head):
            prev, curr = None, head
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev
        nxt = slow.next
        slow.next = None
        tail = reverse(nxt)

        while head and tail:
            nxt = head.next
            nxt_tail = tail.next
            head.next = tail
            tail.next = nxt
            head = nxt
            tail = nxt_tail
        
            

        



        