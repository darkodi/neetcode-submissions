# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):  # nested fn
            if not root:  # base case
                return [True, 0]  # [balanced, height]
            # check if left and right subtrees are balanced and the
            # height from the root's pov
            left, right = dfs(root.left), dfs(root.right)
            # root is balanced iff left ST and right ST are balanced
            # and their height diff is <= 1
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1
            return [balanced, 1 + max(left[1], right[1])]
        return dfs(root)[0]
