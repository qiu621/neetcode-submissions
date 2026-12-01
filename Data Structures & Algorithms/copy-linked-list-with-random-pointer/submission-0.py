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
        curr = head
        node_to_copy = {None:None}
        dummy = prev = Node(x=0)

        while curr:
            node = Node(curr.val)
            prev.next = node

            node_to_copy[curr] = node
            prev = node
            curr = curr.next
        
        curr = head
        while curr:
            node_to_copy[curr].random = node_to_copy[curr.random]
            curr = curr.next

        return dummy.next
            


