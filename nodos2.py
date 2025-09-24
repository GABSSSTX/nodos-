class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class Lista_simple:
    def __init__(self):
        self.head = None

    def prepend(self, data):
        new_node= Node(data)
        new_node.next = self.head
        self.head = new_node  

    def append_tail(self, data):
        node = data
        if self.tail is None:  # lista vacía
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1   

    def __str__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.data))
            current = current.next
        return " -> ".join(values) + " -> None" 
    
lista = Lista_simple()
lista.append_tail(1)
lista.append_tail(2)
lista.append_tail(3)
lista.append_tail(4)
lista.append_tail(5)

print(lista)

