# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = None
        curr = None
        while list1 and list2:
            cond = list1.val <= list2.val
            take = list1 if cond else list2
            if not head:
                head = take
                curr = head
            else:
                curr.next = take
                curr = curr.next
            if cond:
                list1 = list1.next
            else:
                list2 = list2.next
        if remaining := list1 or list2:
            if curr:
                curr.next = remaining
            else:
                return remaining
        return head