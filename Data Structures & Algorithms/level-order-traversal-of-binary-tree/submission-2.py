# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        solution = []

        # level order traversal
        # start que with root
        q = [root]

        while q:
            level = []

            for i in range(len(q)):
                # get first value in queue
                node = q.pop(0)
                # None does not have any attributes
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            
            if level:
                solution.append(level)
        
        return solution

        
        
        