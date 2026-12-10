# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        # subproblem of seeing if same tree, starting with root

        def isSameTree(node, sub):
            if not node and not sub:
                return True
            if not node or not sub:
                return False
            if node.val != sub.val:
                return False
            
            return isSameTree(node.left, sub.left) and isSameTree(node.right, sub.right)

            
        

        # base case
        if not subRoot:
            return True
        if not root: 
            return False
        if isSameTree(root, subRoot):
            return True
        
        # put down normal sub root
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        