# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # each node must be inbetween left and right max

        # inner function for valid

        def valid(lb, root, rb):
            
            if not root:
                return True
            if not lb < root.val < rb:
                return False

            # if we go right left updated
            # if we go left right updated
            return valid(lb, root.left, root.val) and valid(root.val, root.right, rb)


        

        return valid(float("-inf"), root, float("inf"))







        
        