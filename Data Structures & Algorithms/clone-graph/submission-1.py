"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        # make copys
        # use map to know if we have made a copy or not

        if not node:
            return None

        copy = {}

        def dfs(root):

            if root in copy:
                return copy[root]
            
            # if not in copy make copy
            # and add to copy

            add = Node(root.val)
            copy[root] = add

            # append all neighbors to current node
            for n in root.neighbors:
                add.neighbors.append(dfs(n))
            
            return add
        
        return dfs(node)
                


            

            
            

        
        