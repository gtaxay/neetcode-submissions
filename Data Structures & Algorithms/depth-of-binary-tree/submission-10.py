# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        # return depth
        # tree
        # base case end
        if not root:
            return 0

        # return 1 + depth, want max of each side
        return 1 + max(self.maxDepth(root.left),self.maxDepth(root.right))
        