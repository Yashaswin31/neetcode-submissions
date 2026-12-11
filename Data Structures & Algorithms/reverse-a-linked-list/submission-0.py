# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        ans = ListNode(None)
        cur = head
        while cur is not None:
            nxt = cur.next
            cur.next = ans.next
            ans.next = cur
            cur = nxt
        ans = ans.next
        return ans