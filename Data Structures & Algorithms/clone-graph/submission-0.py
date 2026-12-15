"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        old_to_new = {}
        queue = deque([node])
        

        while queue:
            curr = queue.popleft()

            if curr not in old_to_new:
                old_to_new[curr] = Node(curr.val)

            for neighbor in curr.neighbors:
                if neighbor not in old_to_new:
                    old_to_new[neighbor] = Node(neighbor.val) 
                    queue.append(neighbor)
                old_to_new[curr].neighbors.append(old_to_new[neighbor])
        return old_to_new[node]





        
        