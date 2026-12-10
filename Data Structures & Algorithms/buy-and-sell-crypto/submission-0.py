class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #two pointers
        left, right = 0, 1
        # we buy at prices[left] and sell at prices[right]
        max_p = 0
        curr_p = 0
        # O(1) space, O(n) time 
        # the whole algorithm is: for each day, compute 
        # "today's price minus the cheapest earlier price", and keep the best result.
        while right < len(prices):
            # if the price goes down => move left and right
            # left needs to be moved not by 1, but to the right directly, since right
            # could be moved many times (as price drops day by day)
            if prices[right] <= prices[left]:
                left = right 
            # if the price goes up  => move right and remember max profit so far
            else:
                curr_p = prices[right] - prices[left]
                if curr_p > max_p:
                    max_p = curr_p
            right += 1
        return max_p