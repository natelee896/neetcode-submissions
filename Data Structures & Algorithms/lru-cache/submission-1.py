class Node:
    def __init__(self, key=None, val=None):
        self.key = key
        self.val = val
        self.n = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.head = Node()
        self.tail = Node()

        self.head.n = self.tail
        self.tail.prev = self.head
    
    def addNode(self, node):
        node.n = self.head.n
        node.prev = self.head

        self.head.n.prev = node
        self.head.n = node
    
    def removeNode(self, node):
        p, n = node.prev, node.n

        p.n = n
        n.prev = p

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.removeNode(node)
        self.addNode(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.removeNode(node)
        node = Node(key, value)
        self.cache[key] = node
        self.addNode(node)

        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self.removeNode(lru)
            del self.cache[lru.key]

        
