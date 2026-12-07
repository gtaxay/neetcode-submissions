# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def isSameTree(p, q):

            if not p and not q:
                return True

            if not p or not q or (p.val != q.val):
                return False
        
            return isSameTree(p.left, q.left) and     isSameTree(p.right, q.right)


        # second function for isSameTree

        if not subRoot:
            return True
        if not root:
            return False
        if isSameTree(root, subRoot):
            return True
        
        # base cases done, need to or subtreees

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
    
    
        