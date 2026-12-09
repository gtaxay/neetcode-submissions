# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        # level order traversal
        # need q
        # append by level

        q = [root]
        sol = []

        while q:
            level = []
            for _ in range(len(q)):
                node = q.pop(0)
                # if what we popped exits
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            
            if level:
                sol.append(level)
        
        return sol



        