# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cur = head
        length = 0
        while cur is not None:
            length += 1
            cur = cur.next
        if length > 1:
            node = length - n
            if node == 0:
                return head.next
            prev = head
            for itr in range(node - 1):
                prev = prev.next
            prev.next = prev.next.next
            return head
        if length == 1:
            return None