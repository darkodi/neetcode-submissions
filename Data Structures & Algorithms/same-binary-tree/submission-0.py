# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # base cases
        if not p and not q:
            return True
        if not p or not q:
            return False
        # both have same non-null root values
        if p.val != q.val:
            return False
        # root are equal => check the rest
        # recursive check
        # p and q are equal iff
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
