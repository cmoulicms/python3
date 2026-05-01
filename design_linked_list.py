class ListNode:
    def __init__(self, val=0, next_node=None):
        self.val = val
        self.next = next_node

class LinkedList:
    def __init__(self):
        self.dummy = ListNode(-1)
        self.tail = self.dummy

    def append(self, val: int):
        self.tail.next = ListNode(val)
        self.tail = self.tail.next
    
    def to_list(self):
        result = []
        curr = self.dummy.next
        while curr:
            result.append(curr.val)
            curr = curr.next
        return result
    
    def print_list(self):
        curr = self.dummy.next
        elements = []
        while curr:
            elements.append(str(curr.val))
            curr = curr.next
        print("->".join(elements) + "-> None")
    
def create_linked_list(arr):
    linked_list = LinkedList()
    for num in arr:
        linked_list.append(num)
    return linked_list.dummy.next


class Stack:
    def __init__(self):
        self.items = []

    def push(self, val):
        self.items.append(val)
    
    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def is_empty(self):
        return self.size() == 0

    def size(self):
        return len(self.items)