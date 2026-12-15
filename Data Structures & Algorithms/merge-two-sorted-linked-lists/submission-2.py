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
            if list2.val <= list1.val:
                if not head:
                    head = list2
                    curr = head
                else:
                    curr.next = list2
                    curr = curr.next
                list2 = list2.next
            else:
                if not head:
                    head = list1
                    curr = head
                else:
                    curr.next = list1
                    curr = curr.next
                list1 = list1.next
        if list1:
            if curr:
                curr.next = list1
            else:
                return list1
        elif list2:
            if curr:
                curr.next = list2
            else:
                return list2
        return head