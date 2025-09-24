class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class Lista_simple:
    def __init__(self):
        self.head = None

    def append_tail(self, data):
        node = Node(data)
        if self.tail is None:  # lista vacía
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1   
