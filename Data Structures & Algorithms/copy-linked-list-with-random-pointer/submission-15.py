"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old = {}
        cur = head
        while cur:
            old[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        while cur:
            old[cur].next = old.get(cur.next, None)
            old[cur].random = old.get(cur.random, None)
            cur = cur.next
        return old.get(head, None)