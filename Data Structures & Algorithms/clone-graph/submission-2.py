"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        # need to clone graph 
        # make sure is alr cloned (use map)

        if not node:
            return None

        cloned = {}

        def dfs(root):

            if root not in cloned:
                copy = Node(root.val)

                cloned[root] = copy

                for nei in root.neighbors:
                    copy.neighbors.append(dfs(nei))
    
                    
            

            # this returns cloned
            return cloned[root]
        
        return dfs(node)

        
        