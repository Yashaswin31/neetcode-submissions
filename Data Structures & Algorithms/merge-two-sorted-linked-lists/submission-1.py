# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        ans = ListNode(0)
        cur_1 = list1
        cur_2 = list2
        ans_cur = ans
        while cur_1 is not None and cur_2 is not None:
            if cur_1.val < cur_2.val:
                nxt = cur_1.next
                ans_cur.next = cur_1 
                ans_cur = ans_cur.next
                cur_1 = nxt
            else:
                nxt = cur_2.next
                ans_cur.next = cur_2
                ans_cur = ans_cur.next
                cur_2 = nxt
        if cur_1 is not None:
            ans_cur.next = cur_1
        elif cur_2 is not None:
            ans_cur.next = cur_2
        ans = ans.next
        return ans