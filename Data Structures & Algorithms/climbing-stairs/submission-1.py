class Solution:
    def climbStairs(self, n: int) -> int:
        # dp
        beforeLast, last = 1, 1 
        for _ in range(n-1): # space complexity O(1), time complexity O(n)
            beforeLast, last = beforeLast + last, beforeLast
        return beforeLast
        