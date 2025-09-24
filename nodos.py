
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def prepend(self, data):
        new_node= Node(data)
        new_node.next = self.head
        self.head = new_node   

    def traverse(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

        














