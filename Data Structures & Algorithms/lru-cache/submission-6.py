class Node:
    def __init__(self, key, value, prev=None, next = None):
        self.key = key
        self.value = value
        self.next = next
        self.prev = prev

class DLL:
    def __init__(self):
        self.head = self.last = Node(0, 0)

    def append(self, node : Node):
        self.last.next = node
        node.prev = self.last
        node.next = None
        self.last = self.last.next
    
    def delete(self, node : Node):
        if not node:
            return

        if node is self.last:
            self.last = self.last.prev 

        if node.prev:
            node.prev.next = node.next

        if node.next:
            node.next.prev = node.prev
        return node
    
    def remove_front(self):
        return self.delete(self.head.next)
        


class LinkedHashMap:
    def __init__(self):
        self.map = {}
        self.dll = DLL()
    
    def append(self, node : Node):
        self.dll.append(node)
        self.map[node.key]= node
        
    def delete(self, node):
        self.dll.delete(node)
        del self.map[node.key]

    def get(self, key):
        return self.map.get(key, None)

    def size(self):
        return len(self.map)

    def remove_front(self):
        node = self.dll.head.next
        self.delete(node)



class LRUCache:

    def __init__(self, capacity: int):
        self.linked_hashmap = LinkedHashMap()
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        node = self.linked_hashmap.get(key)
        if node is None:
            return -1
        else:
            self.linked_hashmap.delete(node)
            self.linked_hashmap.append(node)
            return node.value
        

    def put(self, key: int, value: int) -> None:
        node = Node(key, value)

        exists = self.linked_hashmap.get(key)
        if exists:
            self.linked_hashmap.delete(exists)

        self.linked_hashmap.append(node)
        if self.capacity < self.linked_hashmap.size():
            self.linked_hashmap.remove_front()
        
