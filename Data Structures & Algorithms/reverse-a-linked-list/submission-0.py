# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # for [0, 1, 2, 3]
        curr = head # 0
        prev = None
        first = True
        while curr: # 0, 1
            print(curr.val)
            next = curr.next # 1, 2
            curr.next = prev # 0->None, 1->0

            # if not first:
            prev = curr # 0
            curr = next # 1
            first = False
        return prev

        # 1 -> 2 -> 3
        