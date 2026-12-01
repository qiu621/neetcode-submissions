"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        prev = dummy = Node(x=0)
        curr = head
        while curr:
            copy = Node(curr.val)
            prev.next = curr
            
            nxt = curr.next
            curr.next = copy
            copy.next = nxt

            curr = nxt
        
        
        prev, curr = dummy,head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next


            prev.next = curr.next

            prev = curr.next
            curr = curr.next.next
        return dummy.next

        
            


