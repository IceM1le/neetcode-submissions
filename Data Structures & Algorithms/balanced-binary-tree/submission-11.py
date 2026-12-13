# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.is_bal = True
        def is_balanced(node):
            if not node: return 0
            left, right = is_balanced(node.left), is_balanced(node.right)
            if not abs((left - right)) <= 1:
                self.is_bal = False
            return max(left, right) + 1
        is_balanced(root)
        return self.is_bal