class Heap:
    def __init__(self):
        self.heap = [0]

    def push(self, val):
        self.heap.append(val)
        index = len(self.heap) - 1

        while index > 1 and self.heap[index] < self.heap[index // 2]:
            tmp = self.heap[index]
            self.heap[index] = self.heap[index // 2]
            self.heap[index // 2] = tmp
            index = index // 2
    
    # def pushMaxHeap(self, val):
    #     self.heap.append(val)
    #     index = len(self.heap) - 1

    #     while index > 1 and self.heap[index] > self.heap[index // 2]:
    #         tmp = self.heap[index]
    #         self.heap[index] = self.heap[index // 2]
    #         self.heap[index // 2] = tmp
    #         index = index // 2

    def pop(self):
        if len(self.heap) == 1:
            return None
        if len(self.heap) == 2:
            return self.heap.pop()

        res = self.heap[1]
        self.heap[1] = self.heap.pop()
        i = 1

        while 2*i < len(self.heap):
            if (2*i + 1 < len(self.heap) and self.heap[2*i + 1] < self.heap[2 * i] and self.heap[2*i + 1] < self.heap[i]):
                tmp = self.heap[i]
                self.heap[i] = self.heap[2*i + 1]
                self.heap[2*i + 1] = tmp
                i = 2*i + 1
            elif self.heap[2*i] < self.heap[i]:
                tmp = self.heap[i]
                self.heap[i] = self.heap[2*i]
                self.heap[2*i] = tmp
                i = 2*i
            else:
                break
        
        return res
    
    def heapify(self, arr):
        arr.append(arr[0])

        self.heap = arr
        cur = (len(self.heap) - 1) // 2

        while cur > 0:

            i = cur
            while 2*i < len(self.heap):

                if (2*i + 1 < len(self.heap) and self.heap[2*i + 1] < self.heap[2*i] and self.heap[i]> self.heap[2*i + 1]):
                    tmp = self.heap[i]
                    self.heap[i] = self.heap[2*i + 1]
                    self.heap[2*i + 1] = tmp
                    i = 2*i + 1

                elif (self.heap[i] > self.heap[2*i]):
                    tmp = self.heap[i]
                    self.heap[i] = self.heap[2*i]
                    self.heap[2*i] = tmp
                    i = 2*i

                else:
                    break
            cur -=1


if __name__ == "__main__":
    heap = Heap()
    # heap.heapify([-3,-2,-3,-1,-2,-4,-5,-5,-6])
    # print(heap.heap)
    heap.push(-3)
    heap.push(-2)
    heap.push(-3)
    heap.push(-1)
    heap.push(-2)
    heap.push(-4)
    heap.push(-5)
    heap.push(-5)
    heap.push(-6)
    print(heap.heap)
    # print(heap.pop())
