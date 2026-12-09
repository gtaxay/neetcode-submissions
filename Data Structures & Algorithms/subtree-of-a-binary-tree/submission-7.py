# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        # go through each node and see if same
        # need a seperate isSameTree Funciton

        def isSameTree(root, sub):
            
            if not root and not sub:
                return True
            if not root or not sub:
                return False
            if root.val != sub.val:
                return False
            
            return isSameTree(root.left, sub.left) and isSameTree(root.right, sub.right)

        # base case no subroot
        # base case no root
        if not subRoot:
            return True
        if not root:
            return False
        if isSameTree(root, subRoot):
            return True
        # or ansewr (looking for one true)
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

        

        