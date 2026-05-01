#Stack operations are O(1) amortized when using dynamic array implementation.
class Stack:
    def __init__(self):            # creating empty list O(1)
        self.stack = [] 
    
    def push(self, value):         # O(1) amortized
        self.stack.append(value) 

    def pop(self):                 # O(1)
        if self.isEmpty():
            raise IndexError('Stack is empty')
        return self.stack.pop()

    def peek(self):                 # O(1)
        if self.isEmpty():
            raise IndexError('Stack is empty')
        return self.stack[-1]
    
    def isEmpty(self):              # O(1)
        return self.size() == 0
    
    def size(self):                 # O(1)
        return len(self.stack)
    
    def __str__(self):
        return f"Stack: {self.stack}"


if __name__ == "__main__":
    stack = Stack()
    
    stack.push(40)
    stack.push(50)
    stack.push(60)
    print(stack)
    stack.isEmpty()
    stack.pop()
    stack.pop()
    stack.pop()
    stack.isEmpty()