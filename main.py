from design_linked_list import Stack, create_linked_list, LinkedList

def test_stack_reversal():
    s = "haah"
    stack = Stack()


    for char in s:
        stack.push(char)
    
    reversed_string = ""
    while not stack.is_empty():
        reversed_string += stack.pop()
    
    print(f"Original: {s}, Reversed: {reversed_string}")

def test_delete_last():
    head = create_linked_list([1,2,3])

    curr = head
    while curr and curr.next:
        curr = curr.next
    
    curr.next = None



if __name__ == "__main__":
    test_stack_reversal()
