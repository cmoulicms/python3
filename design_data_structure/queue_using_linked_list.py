class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class Queue:
    def __init(self):
        self.left = None
        self.right = None
    
    def enqueue(self, value):
        new_node = Node(value)

        if self.right is None:
            self.left = self.right = new_node
        else:
            self.right.next = new_node
            self.right = self.right.next
    

    def dequeue(self):
        if not self.left:
            return None
        
        val = self.left.val
        self.left = self.left.next
        if not self.left:
            self.right = None
        return val


