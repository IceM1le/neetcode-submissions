"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return
        from collections import deque
        queue = deque([node])
        old_to_new = {node: Node(node.val)}
        while queue:
            for _ in range(len(queue)):
                cur = queue.popleft()
                for n in cur.neighbors:
                    if not n in old_to_new:
                        old_to_new[n] = Node(n.val)
                        queue.append(n)
                    old_to_new[cur].neighbors.append(old_to_new[n])
        return old_to_new[node]