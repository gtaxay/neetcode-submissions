# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        # invert tree

        # base case none
        if not root:
            return
        
        # switch left and right
        temp = root.left
        root.left = root.right
        root.right = temp

        # call invertTree

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
        