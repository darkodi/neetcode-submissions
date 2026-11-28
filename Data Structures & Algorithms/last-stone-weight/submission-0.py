class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # min heap appoach: O(n log n) time, O(n) space
        stones = [-s for s in stones] # since heapq is a min-heap, we invert the values to simulate a max-heap
        heapq.heapify(stones) # create a heap from the list of stones
        while len(stones) > 1: # while there are at least two stones left
            first = -heapq.heappop(stones) # get the heaviest stone (- because we inverted the values)
            second = -heapq.heappop(stones) # get the second heaviest stone
            if first != second: # if they are not equal, push the difference back into the heap
                heapq.heappush(stones, -(first - second)) # - because we are inverting the values
        return -stones[0] if stones else 0 # return the weight of the last stone, or 0 if there are no stones left