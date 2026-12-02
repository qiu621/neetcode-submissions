# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        import heapq
        heap = [(node.val, i) for i, node in enumerate(lists) if node]
        
        heapq.heapify(heap)

        head = curr = ListNode()
        while heap:
            _, i = heapq.heappop(heap)
            nxt = lists[i]
            curr.next = nxt
            lists[i] = lists[i].next
            if lists[i] is not None:
                heapq.heappush(heap, (lists[i].val, i))
            curr = curr.next
        return head.next






        