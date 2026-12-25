# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        nodes = []
        pending = [root] if root else []
        while pending:
            queued = []
            level = []
            for node in pending:
                if node:
                    level.append(node.val)
                queued += [n for n in [node.left, node.right] if n]
            pending = queued
            nodes.append(level)
        return nodes