# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        nodes = []
        while head:
            nodes.append(head)
            head = head.next
        # nodes will be 1, 2, 3, 4
        print(nodes)
        # if not head or len(nodes) == 1:
        if len(nodes) <= 1:
            return None
        elif n == len(nodes):
            return nodes[1]
        else:
            nodes[len(nodes) - n - 1].next = nodes[len(nodes) - n - 1].next.next
            # nodes[len(nodes) - n - 1].next = nodes[len(nodes) - n + 1]
        return nodes[0]