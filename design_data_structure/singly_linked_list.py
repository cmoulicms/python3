from typing import Optional

class ListNode:
    def __init__(self, val):
        self.val = val
        self.next: Optional['ListNode'] = None

class LinkedList:
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head

    
    def insertAtHead(self, val):
        new_node = ListNode(val)

        new_node.next = self.head.next
        self.head.next = new_node

        if self.tail == self.head:
            self.tail = new_node

    def insertAtTail(self, val):
        new_node = ListNode(val)

        self.tail.next = new_node
        self.tail = self.tail.next

    def insertAtPosition(self, index, val):
        curr = self.head
        i = 0

        while i < index and curr.next:
            curr = curr.next
            i += 1

        new_node = ListNode(val)
        new_node.next = curr.next
        curr.next = new_node

        if curr == self.tail:
            self.tail = new_node

    def deleteHead(self):
        if self.head.next is None:
            return 
        
        if self.head.next == self.tail:
            self.tail = self.head

        self.head.next = self.head.next.next

    def deleteTail(self):
        if self.head.next is None:
            return 
        
        curr = self.head

        while curr.next != self.tail:
            curr = curr.next

        curr.next = None
        self.tail = curr