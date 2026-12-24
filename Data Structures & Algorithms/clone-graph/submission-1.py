"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if node is None:
            return None

        def bfs(curr):
            clones = {curr: Node(curr.val)}
            queue = deque([curr])

            while queue:
                v = queue.popleft()
                for neighbor in v.neighbors:
                    if neighbor not in clones:
                        clones[neighbor] = Node(neighbor.val)
                        queue.append(neighbor)
                    clones[v].neighbors.append(clones[neighbor])
            return clones[curr]

        return bfs(node)