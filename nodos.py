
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

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def __str__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.data))
            current = current.next
        return " -> ".join(values) + " -> None"

lista = Lista_simple()
lista.append(1)
lista.append(2)
lista.append(3)
lista.append(4)
lista.append(5)

print(lista)








        














