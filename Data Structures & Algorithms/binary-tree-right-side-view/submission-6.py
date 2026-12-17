# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        res = []
        from collections import deque
        queue = deque([root])
        while queue:
            lvl = len(queue)
            for i in range(lvl):
                node = queue.popleft()
                if node.right: queue.append(node.right)
                if node.left: queue.append(node.left)
                if i == 0:
                    res.append(node.val)
        return res