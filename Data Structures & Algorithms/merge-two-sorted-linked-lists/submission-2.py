# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head1 = list1
        head2 = list2
        cur1 = head1
        cur2 = head2
        ans = ListNode(None)
        anscur = ans
        while cur1 is not None and cur2 is not None:
            if cur1.val > cur2.val:
                anscur.next = cur2
                anscur = cur2
                head2 = head2.next
                cur2 = head2
            elif cur1.val < cur2.val:
                anscur.next = cur1
                anscur = cur1
                head1 = head1.next
                cur1 = head1
            elif cur1.val == cur2.val:
                anscur.next = cur2
                anscur = cur2
                head2 = head2.next
                cur2 = head2
                anscur.next = cur1
                anscur = cur1
                head1 = head1.next
                cur1 = head1
        while cur1 is not None:
            anscur.next = cur1
            anscur = cur1
            head1 = head1.next
            cur1 = head1
        while cur2 is not None:
            anscur.next = cur2
            anscur = cur2
            head2 = head2.next
            cur2 = head2
        ans = ans.next
        return ans