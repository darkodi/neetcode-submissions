class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        prev2, prev1 = 0, 0 # add 0 0 before nums, O(1) space
        for money in nums:
            prev2, prev1 = prev1, max(money + prev2, prev1)
        return prev1