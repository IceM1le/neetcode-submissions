# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root: return 0
        self.counter = 0
        def is_good(node, maximum):
            if not node: return
            if node.val >= maximum:
                self.counter += 1
                maximum = max(maximum, node.val)
            is_good(node.left, maximum)
            is_good(node.right, maximum)
        is_good(root, root.val)
        return self.counter