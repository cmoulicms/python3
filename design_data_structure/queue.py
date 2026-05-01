class Queue:
    def __init__(self):
        self.queue = []
        self.front = 0
    
    def enqueue(self,value):
        self.queue.append(value)
    
    def dequeue(self):
        if self.isEmpty():
            raise IndexError('Queue is empty')
        value = self.queue[self.front]
        self.front +=1
        return value

    def isEmpty(self):
        return len(self.queue) == 0
    
    def peek(self):
        return self.queue[self.front]

    def size(self):
        return len(self.queue) - self.front

if __name__ == "__main__":
    queue = Queue()
