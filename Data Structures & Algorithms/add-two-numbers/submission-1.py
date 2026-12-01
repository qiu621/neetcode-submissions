# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        dummy = prev = ListNode()
        while l1 or l2 or carry:
            left = right = 0
            if l1:
                left = l1.val
                l1 = l1.next
            if l2:
                right = l2.val
                l2 = l2.next
            total = left + right + carry
            val, carry = total % 10, total // 10
            prev.next = ListNode(val=val)
            prev = prev.next
        return dummy.next

        