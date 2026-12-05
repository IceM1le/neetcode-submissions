# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None        
        while slow:
            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt
        cur = head
        while prev.next:
            tmp1, tmp2 = cur.next, prev.next
            cur.next = prev
            prev.next = tmp1
            cur, prev = tmp1, tmp2