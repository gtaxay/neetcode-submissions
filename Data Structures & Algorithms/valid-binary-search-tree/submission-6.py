# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # left and right are bounds
        def valid(left, node, right):

            if not node:
                return True

            if not (left < node.val < right):
                return False
            
            # when going left the new max is the current
            # when going right the new min is the current
            return valid(left, node.left, node.val) and valid(node.val, node.right, right)
        return valid(float("-inf"), root, float("inf"))

        
        