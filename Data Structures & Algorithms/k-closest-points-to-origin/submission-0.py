class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        for x, y in points:
            dist = x**2 + y**2 # no need to do sqrt for the distance
            minHeap.append([dist, x, y])
        # make min heap
        heapq.heapify(minHeap) # O(n)
        res = []
        while k > 0: # do the pop k-times
            _, x, y = heapq.heappop(minHeap) # O(logn)
            res.append([x,y])
            k -=1 
        return res