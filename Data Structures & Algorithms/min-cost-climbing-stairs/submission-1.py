class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        a, b = cost[-1], 0 # a points to last elem, b points to 0 (top of the stairs)
        for i in range(len(cost)-2, -1, -1): # len(cost)-2 = elem before last one
            a, b = min(cost[i] + a, cost[i] + b), a # O(1) space
        return min(a,b)
            