# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dop = 0
        res = ListNode()
        cur = res
        while l1 or l2 or dop:
            num1 = l1.val if l1 else 0
            num2 = l2.val if l2 else 0
            summ = num1 + num2 + dop
            dop = summ // 10
            num = summ % 10
            cur.next = ListNode(num)
            cur = cur.next
            if l1: l1 = l1.next
            if l2: l2 = l2.next
        return res.next