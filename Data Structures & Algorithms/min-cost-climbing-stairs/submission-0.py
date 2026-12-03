class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #         0   1   2     3
        # cost = [10, 15, 20] , 0
        # cost[i] = 2, cost[i+1] = 3, cost[i+2] = 0
        cost.append(0) # add 0 after the end (the TOP)
        for i in range(len(cost)-3, -1, -1): # len(cost)-3 = index 1
            cost[i] = min(cost[i] + cost[i+1], cost[i] + cost[i+2]) # write the min
        return min(cost[0], cost[1]) # You may choose to start at the index 0 or the index 1 floor.
        