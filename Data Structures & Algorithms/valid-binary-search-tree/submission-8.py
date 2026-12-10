# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # tree
        # needs bounds
        # if going right left bound changes
        # if going left right bound changes


        # base case

        def helper(lb, node, rb):

            if not node:
                return True
            
            # not correct return false
            if not (node.val > lb and node.val < rb):
                return False
            
            return helper(lb, node.left, node.val) and helper(node.val, node.right, rb)
        



        # first node between anything
        return helper(float("-inf"), root, float("inf"))
        
        
        