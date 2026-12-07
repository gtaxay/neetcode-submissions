# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        # base case doesnt exist
        if not root or not p or not q:
            return None
        
        # need to split into going left or right
        # split based on root.val
        # know BST properties

        # if both less go left
        if max(p.val, q.val) < root.val:
            return self.lowestCommonAncestor(root.left, p, q)

        # if both greater go right
        elif min(p.val, q.val) > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        else:
            return root
            
        
        