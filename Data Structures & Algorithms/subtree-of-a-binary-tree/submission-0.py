# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isEqual(self, node1, node2):
        if not (node1 or node2):
            return True
        elif node1 and node2:
            return node1.val == node2.val and self.isEqual(node1.left, node2.left) and self.isEqual(node1.right, node2.right)
        return False

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # if not (root and subRoot):
        #     return True
        # elif root and subRoot and root.val == subRoot.val
        # return False
        if root:
            return self.isEqual(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        else:
            return not subRoot