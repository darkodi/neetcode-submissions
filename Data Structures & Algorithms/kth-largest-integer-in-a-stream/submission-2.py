class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.min_heap = nums
        heapq.heapify(self.min_heap) # make a min-heap from the list of numbers
        # reduce heap to k
        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)
        
    #  Adds the integer val to the stream and returns the kth largest integer in the stream.
    def add(self, val: int) -> int:
        # idea is to maintain a min-heap of size k => kth largest element will be at the root of the min-heap
        heapq.heappush(self.min_heap, val)
        if len(self.min_heap) > self.k: 
            heapq.heappop(self.min_heap) # to maintain k length, but only if heap len > k
        return self.min_heap[0]

        
