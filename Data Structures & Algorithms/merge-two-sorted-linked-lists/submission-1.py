# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def print(self, label, head):
        nodes = []
        curr = head
        while curr:
            nodes.append(curr.val)
            curr = curr.next
        print(f'{label}: {nodes}')
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # if not list1:
        #     return list2
        # elif not list2:
        #     return list1
        # else:
        head = None
        curr = None
        while list1 and list2:
            self.print("list1", list1)
            self.print("list2", list2)
            if list2.val <= list1.val:
                if not head:
                    head = list2 # 1
                    curr = head # 1
                    # curr = list2
                else:
                    curr.next = list2
                    curr = curr.next
                list2 = list2.next # 3
            else:
                if not head:
                    head = list1
                    curr = head
                    # curr = list1
                else:
                    curr.next = list1 #, 1
                    curr = curr.next
                list1 = list1.next # 2
            self.print("head", head)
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
            # while list1:
            #     curr.next = list
        return head




        