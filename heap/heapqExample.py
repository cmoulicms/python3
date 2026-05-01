import heapq

# convert normal list into a heap (in place)
nums = [4,6,3,9,2,13,23,19]
heapq.heapify(nums)
heap = nums


#insert element into the heap  
heapq.heappush(heap, 13)

# remove and return the smallest element
heapq.heappop(heap)

# push then pop in one operations
# most efficient then heappush() + heappop()
heapq.heappushpop(heap, 5)

# pop smallest then push new element, heap must not be empty
heapq.heapreplace(heap, 17)

# find K largest elements
heapq.nlargest(3, heap)

# find K smallest elements
heapq.nsmallest(2, heap)

# heap based merge function used to merge already-sorted iterable into a single sorted stream
# heapq.merge()

print(heap)
