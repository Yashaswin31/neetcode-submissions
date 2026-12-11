# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        final_ans = ListNode(float('-inf'))
        def mergedLists(list1, list2):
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
        for i in range(len(lists)):
            final_ans = mergedLists(final_ans, lists[i])
        final_ans = final_ans.next
        return final_ans

