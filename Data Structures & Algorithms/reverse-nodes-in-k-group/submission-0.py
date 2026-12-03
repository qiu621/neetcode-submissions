# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        prev = None
        curr = left = head
        dummy = prev_head = ListNode(next=head)
        j = 0
        while True:
            i = 0
            for _ in range(k):
                if not curr:
                    break
                curr = curr.next
                i += 1
            if i != k:
                break

            for _ in range(k):
                nxt = left.next
                left.next = prev
                prev = left
                left = nxt
            # if j == 1:
            #     print(prev.val)
            #     print(prev_head.val, prev_head.next)
            #     break 
            nxt_head = prev_head.next
            prev_head.next = prev
            prev_head = nxt_head
            prev_head.next = curr

        return dummy.next
 
        